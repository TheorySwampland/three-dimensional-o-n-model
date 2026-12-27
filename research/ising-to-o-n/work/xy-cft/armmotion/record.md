# 高斯格胞报告上两端相对的热窗配对

**原格及极限推导，待复核。** 将[两态的模中线](midpoint.md)用于[全部有限盒的共同坐标](../relative/metric.md)。下文用**有限张报告的平方根纯化**，不把它等同于原格未读真平面的量子约化。得到真实两份报告的相对一阶式，导数是同一盒上二阶可积的标记。常数对盒内报告数只有多项式损失，第零阶可无损。无需 W。

## 报告与矩阵

在三维 XY 的真实格距、或其磁聚点，取 $D$ 中 $N$ 个双色高斯格胞报告，
$$
                   Z=S+\zeta,\qquad \zeta\sim\mathcal N(0,I)
$$
且噪声独立于信号。每个格胞的固定阶信号矩有共同上界。允许取有空隙的两个子表 $Z=(x,y)$，也可把不用的格胞放入 $y$。两个输入 $q,q'$ 一律为同样的两张表，信号的联合律可不同。令 $p$ 为整份报告的 Lebesgue 密度，$\mathcal H_x=L^2(dx)$，$\mathcal H_y=L^2(dy)$。以 $T_q:\mathcal H_y\to\mathcal H_x$ 表核为 $\sqrt{p(x,y)}$ 的算子。令 $H_x=-\nabla_x^2+|x|^2$，固定 $0<\lambda<1$，置
$$
   \tau=\frac{e^{-H_x}}{\operatorname{Tr}e^{-H_x}},\qquad
   W_q=\big(\sqrt{1-\lambda}\,T_q,\sqrt{\lambda}\sqrt\tau\big),
   \qquad \rho_q=W_qW_q^* .
$$
于是 $\rho_q$ 忠实、迹一。额外分支使用固定参考态，只为避开零奇值。$\lambda$ 可任意小，以下第零阶的界与它无关。

取两个实有界光滑的 $x$ 表测试 $A,B$，作乘子，下文各个固定阶偏导数有共同界。记
$$
         F_q(t;A,B)=
      \operatorname{Tr}(\rho_q^{1/2-it}A\rho_q^{1/2+it}B).
$$
这正是[中线配对](midpoint.md#结论)，Hilbert 空间为 $\mathcal H_x$ 上的 Hilbert–Schmidt 算子，标准向量 $\sqrt{\rho_q}$。对每个实际输入有
$$
                 F_q(t;A,B)=F_q(-t;B,A).
$$
在 $t=0$，它等于对概率核 $|\sqrt{\rho_q}(x,x')|^2 dx\,dx'$ 的两端乘积测试。若 $B=1$，则任意 $t$ 的读数就是 $(1-\lambda)q(A)+\lambda\operatorname{Tr}(\tau A)$。所以加这类窗不会失去原报告的单表读数。

## 实际距离和割线

令 $\mathfrak h(q,q')=\|\sqrt{p'}-\sqrt p\|_2$，$v_D=u_D(q')-u_D(q)$ 用[有限盒的范数](../relative/metric.md#实际格胞和增益)。则对紧 $t$ 区间、固定整数 $k\ge0$，
$$
  \boxed{\quad
     |\partial_t^k(F_{q'}-F_q)|
        \le C_k(1+N+|\log\lambda|)^{m_k}
                    \mathfrak h(q,q'),\qquad
      \mathfrak h(q,q')\le C N\|v_D\|_D .
       \quad}                                                       \tag{1}
$$
可取 $m_0=0$。若只要第零阶，$A,B$ 只须有界可测。第二式若用子表读数，可把距离和 $N,\|v_D\|_D$ 都用包含全部所需字母的原盒计。对固定 $D,\lambda$，当 $q,q'$ 同时趋于同一基准格胞律 $q_*$ 时，存在实 $g_{k,t}\in L^2_0(q_*)$，使
$$
  \boxed{\quad
      \partial_t^k(F_{q'}-F_q)
         =N\int g_{k,t}(Z)v_D(Z)\,dq_*(Z)+o(\|v_D\|_D),\qquad
      \|g_{k,t}\|_2\le C_k(1+N+|\log\lambda|)^{m_k}.
       \quad}                                                       \tag{2}
$$
可取 $g_{k,t}(A,B)=(-1)^k g_{k,-t}(B,A)$。这里的余项是**两份输入彼此之差**的低阶量。没有要求它们到 $q_*$ 的距离与彼此距离可比。若某步的两份报告都趋于同一不动场，(2) 对这一真实步直接成立。

## 平方根不损失距离

在任意两个 Hilbert–Schmidt 算子 $W,W'$ 上有
$$
     \|\sqrt{W'W'^*}-\sqrt{WW^*}\|_2\le\sqrt2\|W'-W\|_2 .           \tag{3}
$$
这里及下文矩阵二阶范数指 Hilbert–Schmidt 范数。对自伴矩阵
$$
               S(W)=\begin{pmatrix}0&W\\ W^*&0\end{pmatrix}
$$
用绝对值。分别以 $S(W')$、$S(W)$ 的本征基作行列基，绝对值之差的每项由原差乘 $(|a|-|b|)/(a-b)$ 给出，$a=b$ 时原差该项为零。故绝对值在二阶范数收缩。取左上角得 (3)。特别两份标准向量距离至多 $\sqrt{2(1-\lambda)}\,\mathfrak h$。

平方根密度满足
$$
       \sqrt{p'}-\sqrt p=\frac N2 v_D
                                \int_0^1 p^{(1-s)/2}(p')^{s/2}\,ds .
                                                                    \tag{4}
$$
这是相同参考下的对数差。中间积分不超过 $\sqrt p+\sqrt{p'}$，且 $|v_D|\le\|v_D\|_D(1+|Z|^2/N)^3$。各坐标固定阶矩一致有界，故 (4) 给第二项的距离估计。固定盒上，按[当下输入的带权极限](../relative/metric.md#实际格胞和增益)，可在二阶中把积分换成 $\sqrt{p_*}$，误差 $o(\|v_D\|_D)$，先用紧集上一致收敛再用更高矩控制大字母。
## 系数仅付盒的多项式

写 $X=\sqrt{\rho_q}$。对任意固定整数 $l\ge1$，有
$$
    \|(1+H_x)^l AX\|_2+\|(1+H_x)^l X\|_2
                                     \le C_l(1+N)^l .              \tag{5}
$$
确实以 $X$ 作右因子的二阶范数等于以 $W_q$ 作右因子，用 $X^2=W_qW_q^*$，可先作有界左截断。高斯卷积给出每个固定多重指标 $\alpha$ 的
$$
          \frac{\partial^\alpha p(Z)}{p(Z)}
                        =E[(-1)^{|\alpha|}\mathrm{He}_\alpha(\zeta)\mid Z]
$$
其中 $\mathrm{He}_\alpha$ 为标准 Hermite 多项式。故 $\partial^\alpha\sqrt p/\sqrt p$ 是这类条件期望的有限多项式，在 $q$ 下每个固定阶范数只依赖 $|\alpha|$ 和阶数。再乘任意固定数目坐标同样成立。将 $(1+H_x)^l$ 展开为至多 $C_l(1+N)^l$ 项，得到 $T_q$ 一侧。所有分布导数均已在二阶中，或先对 Hermite 基作分部积分即可。对 $\sqrt\tau$，各坐标是同一份一维热振子的张量，任意固定次坐标和导数有固定二阶矩。可直接用升降算子在第 $n$ 态上至多付 $C_l(1+n)^l$ 及归一几何尾。于是有 (5)，$B$ 同样。

令 $P_n=\mathbf1_{\{\rho_q<e^{-n}\}}$。对 $n\ge C(1+N+|\log\lambda|)$，由 $\rho_q\ge \lambda\tau$ 有
$$
        \|\mathbf1_{\{H_x\le n/2\}} P_n\|
                 \le (\operatorname{Tr}e^{-H_x}/\lambda)^{1/2} e^{-n/4}
                 \le C e^{-n/8}.
$$
取伴随后以 (5) 切去其余振子高能段，得
$$
        \|P_n AX\|_2+\|P_n X\|_2\le C_l[(1+N)/n]^l .
$$
因此 $\|(\log\rho_q)^m AX\|_2$ 和 $\|(\log\rho_q)^m X\|_2$ 由 $C_m(1+N+|\log\lambda|)^m$ 控制，按二进段取 $l>m$。右作用的界用 $\|A X(\log\rho_q)^m\|_2\le\|A\|\|(\log\rho_q)^m X\|_2$。左右强对易，故同一界也控制
$$
                          \|(\log\Delta_q)^m AX\|_2 .
$$
用这些界与[中线的两态估计 (1)](midpoint.md#结论)得第一式。常数保持多项式，因为该证明的高阶导数只用有限差分与谱矩，且本页 $A,B$ 有界。第零阶纯用 (3) 及中线零阶界，也可将 $\lambda$ 连续撤去。有限两个格胞向量维数以外没有矩阵秩、最小概率或最小特征值的代价。

## 标记只在同一盒内

这里需要 (3) 的割线版本。记 $S_*=S(W_{q_*})$。定义实线性有界算子 $\mathcal D$ 如下。将 $S(U)$ 在 $S_*$ 的本征基中逐项乘以
$$
                 m(a,b)=\frac{|a|-|b|}{a-b} .
$$
在相同非零值处取符号，在双零处任取零，然后只取左上角。于是 $\|\mathcal D\|\le\sqrt2$。对任一固定的左上角二阶测试 $Z$，有
$$
     \langle Z,\sqrt{\rho_{q'}}-\sqrt{\rho_q}\rangle_2
        =\langle Z,\mathcal D(W_{q'}-W_q)\rangle_2
                                  +o(\|W_{q'}-W_q\|_2).            \tag{6}
$$
证明向 $Z$ 传递 (3) 的差商乘子。在谱的固定紧区间上，$m$ 只在双零处可能不连续。用连续函数在该处一小方盒之外精确代替，再作二元多项式一致逼近；左、右谱作用因 $S(W_q),S(W_{q'})$ 算子范数收敛而收敛。小方盒误差至多常数乘
$$
      \|\mathbf1_{[-r,r]}(S(W_{q'}))\,
               \operatorname{diag}(Z,0)\|_2 .
$$
先取极限上界再令 $r\downarrow0$，以连续谱截断上盖。因 $\rho_{q_*}$ 忠实，$S_*$ 的核在右侧空间，与左上角测试正交。故误差消失。这一证明只要测试有共同强极限，可在紧的测试族上一致使用。

将[基态一阶项 (6)](midpoint.md#在固定基态的真正一阶项)的 $\partial_t^k G_t$ 作 $Z$，先用 (6) 再用 (4)。由此得到的实线性泛函在 $L^2(q_*)$ 上有界，因为
$$
       s\ \longmapsto\,
           \big(\sqrt{1-\lambda}\,s\sqrt{p_*},\,0\big)
$$
的算子范数至多一。表示向量即为 (2) 的 $g_{k,t}$，其范数由前节及[中间向量 (4)](midpoint.md#用同一份中间向量)控制。可减去常数，因为 $N\int v_D\,dq_*=o(\|v_D\|_D)$，对密度差用和 (4) 同样的证明。按 $A,B$ 交换及 $t$ 反向作平均，取得所列对称性。

在实际光滑报告族的单个参数值上，也可用速度代替割线。此时 $N v_D$ 换成[实际伸缩得分](../aperture/score.md#窗与得分) $G_R$，时间导数之外的伸缩导数等于 $E[g_{k,t}G_R]$。确实固定表的 $\sqrt p$ 关于伸缩参数在二阶可微，导数为 $G_R\sqrt p/2$，由该文多项式上界、固定表的一致高矩及紧输出上的微分得到。这里仅在一份采样律上配对。

这给出实际报告上局域标记的相对一阶展开。$A,B$ 交换对称性没有把**两个不同位置的标记各自放大一步**。若要用于[两点相对配对](../relative/README.md#固定两点的比较)，仍须该传递以及接到实际更新的切向。
