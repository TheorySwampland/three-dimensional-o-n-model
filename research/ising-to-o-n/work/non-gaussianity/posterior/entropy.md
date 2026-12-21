# 用相对熵填满任意固定精度的观测间隙

取[分层观测](../mirror/interval.md)的三维临界 XY 自由态。只沿满足下式的半径工作，
$$
       X_r/X_R\le C_0(r/R)^{3/2},\qquad 1\le r\le R .                 \tag{1}
$$
固定有界长方体 $Q$，包含边界的约定固定。令
$$
 U=(s_x/\sqrt{X_R})_{x\in RQ},\quad A=\mathbb E U U^{\mathsf T},
 \qquad Y_t=\sqrt t\,U+Z ,
$$
$Z$ 是标准实高斯，独立于自旋。每点有两个实坐标，等价于[复观测](../mirror/noise.md)的 $\lambda=t/2$。由 $A=G_{RQ}\otimes I_2/(2X_R)$ 及[两尺度估计](../../infrared/scale.md)有 $\|A\|_{\rm op}\le C_Q$。矩阵 $G_{RQ}$ 是无限态点积核的限制。记
$$
       d_R(t)=D\big(\mathcal L(Y_t)\,\Vert\,\mathcal N(0,I+tA)\big)
$$
为相对于同协方差高斯律的相对熵。

## 结论

每个固定 $T<\infty$ 都有
$$
        \sup_{R,\ 0\le t\le T} (d_R(t)+d_R'(t))<\infty .              \tag{2}
$$
若沿这些半径的归一磁场所有子列极限均为高斯，则
$$
        \boxed{\qquad
          \lim_{R\to\infty}\sup_{0\le t\le T}
                   (d_R(t)+d_R'(t))=0 .
            \qquad}                                                \tag{3}
$$
因而任意固定精度参数下，整盒所有报告的联合律与同协方差高斯律的总变差趋零。这里没有层宽或留间隙的要求。(3) 的熵结论也适用于任取格点子集，乃至对全盒报告作任意线性变换并加独立高斯噪声，由数据处理不等式即得。导数控制的预测结论见[后验误差](prediction.md)。

先用[薄层平方和](../mirror/layer.md)得到有间隙时的一致熵界，允许它随间隙倒数多项式发散。把间隙平移再取平均，缺失处的相对熵代价只需支付**全盒熵的导数**乘间隙比例。若全盒熵很大，就可选取依赖于它的间隙，迫使熵在有限精度范围内发散。这给出 (2)。随后使用固定间隙的极限得到 (3)。

## 局部的熵导数比较

先取任意有界中心化有限维实向量 $U$。允许各个坐标以不同精度 $\tau_i\ge0$ 观测。写 $\tau=\operatorname{diag}(\tau_i)$，采用充分统计量
$$
    B_\tau=\tau U+W_\tau,\quad W_{\tau,i}=W_i(\tau_i),\qquad
    m_\tau=\mathbb E[U\mid B_\tau],\quad
    H_\tau=(I+A\tau)^{-1}A,\quad r_\tau=m_\tau-H_\tau B_\tau ,
$$
其中 $W_i$ 为独立标准布朗运动，独立于信号。零精度的坐标可丢弃。$H_\tau=A^{1/2}(I+A^{1/2}\tau A^{1/2})^{-1}A^{1/2}$，故 $0\le H_\tau\le A$，而 $H_\tau B_\tau$ 是最佳线性预测。记 $d(\tau)$ 为报告相对同协方差高斯的熵，等精度时简记 $d(t)$。则
$$
     \partial_{\tau_i}d(\tau)=\tfrac12\mathbb E|r_{\tau,i}|^2,
     \qquad d'(t)=\tfrac12\mathbb E\|r_{tI}\|^2 .                    \tag{4}
$$
确实，先用[创新公式](../../ising-iii/plateau/information.md#熵与条件协方差)对相对纯噪声的熵求导，每次只增加一个坐标的精度，得到 $\tfrac12\mathbb E|m_{\tau,i}|^2$。扣除高斯输入的同一公式即得 (4)，因为对数高斯密度比是二次式，两律取期望相同，且线性投影误差正交。零精度取右导数。

令 $\mathcal F_\tau$ 为相应的全部观测历史，端点统计量充分。对于 $\sigma\ge\tau$ 逐坐标成立时，有
$$
 \boxed{\quad
     (I+A\tau)r_\tau
       =\mathbb E[(I+A\sigma)r_\sigma\mid\mathcal F_\tau].
       \quad}                                                       \tag{5}
$$
这是因为左侧等于 $(I+A\tau)m_\tau-A B_\tau$，而 $m_\tau$ 是条件均值鞅，$\mathbb E[B_\sigma\mid\mathcal F_\tau]=B_\tau+(\sigma-\tau)m_\tau$。

取任意坐标子集的投影 $\Pi$。在 $\sigma=tI$、$\tau=tI-(t-s)\Pi$、$0\le s\le t\le T$ 时，由 (5)
$$
     \Pi r_\tau=(I+(t-s)\Pi H_\tau\Pi)
                       \mathbb E[\Pi r_{tI}\mid\mathcal F_\tau].
$$
所以只给这些坐标降精度的代价有局部上界
$$
 \boxed{\quad
      0\le d(t)-d(t(I-\Pi))
            \le \tfrac12 t (1+T\|A\|_{\rm op})^2
                                  \mathbb E\|\Pi r_{tI}\|^2 .
       \quad}                                                       \tag{6}
$$
这里已沿 $s$ 从零至 $t$ 积分。估计控制的是偏离线性预测的量。用全部后验均值代替，右侧可能包含发散的普通平方泡图。取 $\Pi=I$，相同推导还给
$$
             d'(s)\le (1+T\|A\|_{\rm op})^2 d'(t)
                \qquad(0\le s\le t\le T).                           \tag{7}
$$

## 有间隙的报告熵

回到 (1)，在 $0\le t\le T$ 固定足够小的层宽 $l>0$，相对于 $R$ 归一。以周期 $l$ 在时间轴删去比例 $0<\delta\le1/2$ 的开间隙，作均匀的实数平移 $a\in[0,l)$。记 $\Pi_a$ 为落在间隙内全部格点坐标的投影，每个坐标被删概率恰为 $\delta$。记 $d_{R,a}^\delta(t)=d(t(I-\Pi_a))$。以下有
$$
 \sup_{a,\,t\le T} d_{R,a}^\delta(t)\le C_T\delta^{-3}
          \qquad(0<\delta\le1/2).                                   \tag{8}
$$
特别是 $\delta$ 可以任意依赖 $R$。若沿本列磁场极限均为高斯，则对每个固定 $\delta$ 和 $t$，
$$
                   \mathbb E_a d_{R,a}^\delta(t)\to0.                \tag{9}
$$

证明 (8)。设各保留层为 $D_j$，按时间排序，层数至多 $C_{Q,l}$。令 $\gamma_j$ 为该层匹配的高斯报告律，$\Gamma=\bigotimes_j\gamma_j$。在每层之前取一张真自旋面，使其时间包含于或晚于前一保留层的末时刻，离本层格点至少
$b=\max(1/R,\delta l)$。可直接取前一层末格面，第一层则取盒外较远的面。先给定到该面为止的全部真自旋，令 $p_j$ 为本层报告对 $\gamma_j$ 的条件密度。

下面把[薄层估计 (1)](../mirror/layer.md)中 $F=1$ 的常数写明。对 $R\ge1/l$，取 $b\le1$，即使层因触到边界而变窄，所有积分都可用层宽上界 $l$。跨面核上界 $C_b$ 可取 $C b^{-3/2}$。该文 (4) 之前关于指定最近点对的额外损失至多 $C_l b^{-C}$，因为只固定至多两个根，其余每个单点圈至多用一次 $C_b$，每个跨面二圈至多用两次。其它圈的逐边估计都不需 $b$。对单点圈和跨面二圈的个数 $h_1,h_2$ 求和后，所付的常数至多为
$$
      C_l b^{-C}\sum_{h_1,h_2\ge0}
               \frac{C_b^{h_1+2h_2}}{h_1!\,h_2!}
      \ \le\ C_l b^{-C}\exp(C b^{-3}).
$$
只用该文平方和的离散积分估计，未用位置紧性，故不另要求 $b$ 固定。由[单层 Hermite 展开](../mirror/interval.md#一层的条件密度)，取 $l$ 足够小使次数方向的比至多 $1/2$，得
$$
         \mathbb E\int p_j^2\,d\gamma_j
                   \le \exp(C_{Q,l}\delta^{-3}).
                                                                    \tag{10}
$$
在 $R<1/l$ 时对数熵可直接用 $t\mathbb E\|U\|^2/2$ 控制。

现在仅以前面各层的报告作条件，相应密度记为 $q_j$。这些报告只用上述过去和独立噪声，故 (10) 对 $q_j$ 仍由 Jensen 成立。令 $P,Q_*$ 分别是保留层的真实联合律和匹配高斯联合律，则
$$
 \begin{aligned}
 d_{R,a}^\delta(t)
     &=D(P\Vert\Gamma)-D(Q_*\Vert\Gamma)\\
     &\le \sum_j\mathbb E_P\log q_j
      \le \sum_j\log\mathbb E_P q_j
      \le C_T\delta^{-3}.
 \end{aligned}                                                       \tag{11}
$$
第一式用二次对数密度比，最后用 $\mathbb E_P q_j=\mathbb E\int q_j^2d\gamma_j$。

证明 (9)。固定间隙后，[分层观测 (1)](../mirror/interval.md)给出 $\|P-Q_*\|_{\rm TV}\to0$，除了零测的一端恰落在盒边的平移可忽略不计。层宽可预先选到适于整个 $[0,T]$。为升级到熵，令 $p=dP/d\Gamma=\prod_j q_j$。由 (10) 及 $\mathbb E_P q_j^{-1}\le1$，$\log p$ 在 $P$ 下绝对值一致可积。对 $h=\max(-L,\min(L,\log p))$，相对熵变分式给
$$
 D(Q_*\Vert\Gamma)\ge \mathbb E_{Q_*} h
                 -\log\int e^h d\Gamma
       \ge \mathbb E_P h-2L\|P-Q_*\|_{\rm TV}-e^{-L}.
$$
先令 $R\to\infty$ 再令 $L\to\infty$，由 (11) 第一式即得熵趋零。对平移用 (8) 作支配收敛。

## 全盒熵的微分不等式

对 (6) 取平移平均，得到
$$
   d_R(t)\le \mathbb E_a d_{R,a}^{\delta}(t)
                     + C_T\delta\,d_R'(t)
         \le C_T\delta^{-3}+C_T\delta\,d_R'(t).                      \tag{12}
$$
取 $T\ge1$，两个常数可共用。若 $d_R(t)>16 C_T$，选
$\delta=(2C_T/d_R(t))^{1/3}$，得
$$
                    d_R'(t)\ge c_T\,d_R(t)^{4/3}.
$$
每个固定 $R$ 的全盒熵在 $[0,T]$ 上有限且不减。若在 $t\le T/2$ 越过门槛，此后直至 $T$ 都有上式。积分 $d_R^{-1/3}$ 的导数，得到 $d_R(t)^{-1/3}\ge c_T(T-t)/3$。故在 $[0,T/2]$ 全盒熵一致有界。再由 (7) 在 $[T/4,T/2]$ 积分，全盒导数在 $[0,T/4]$ 一致有界。任意放大固定的 $T$ 即得 (2)。

在高斯极限的假设下，回到 (12) 第一个不等式。固定 $t,\delta$ 后用 (9) 和 (2)，再送 $\delta\downarrow0$，得到 $d_R(t)\to0$。由单调性和 (7) 在更大区间积分即得 (3)。这一步无需将固定间隙的高斯极限估计应用于随 $R$ 缩小的间隙。
