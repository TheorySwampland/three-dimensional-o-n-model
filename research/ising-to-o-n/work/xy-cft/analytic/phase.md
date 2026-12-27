# 把每个输入的原格位移换成同一份微观平均

**研究推导，待复核。** 取[移动真壁](mobile.md)及[两种位移集合](carrier.md)。本页中 $i$ 为输入所在层，$l$ 为已经过的报告步数，$j=i+l$。写
$$
       \mathcal P_{j:i}=\mathcal P_{j-1}\cdots\mathcal P_i,\qquad
       A_{j:i}=A_{j-1}\cdots A_i,\qquad
       R_{j:i}=R_{j-1}\cdots R_i.
$$
空乘积取恒等。取第 $i$ 层一个支在 $B_{L^2}$ 以内的中心化实字母输入 $Z$，满足有限群对称及内部反号偶性。$h=\lceil c_0 L\rceil$，$c_0>0$ 固定充分小，$L=\log(e/d)$。使用 $l\le C_* L$ 的窗口，$C_*$ 可取任意充分大的固定数。

在继续之前将两组参数分开。设
$$
            M_\infty=\|Z\|_\infty,\quad
                M_1=E_{q_i}|Z|,\qquad m_*=\sqrt{M_\infty M_1}.
$$
实际相对递推的误差项将用
$$
              M_\infty\le d^{-\epsilon_1},\quad
                      M_1\le d^{2-\epsilon_1}                       \tag{1}
$$
于充分小固定 $\epsilon_1>0$。初端只用 $M_\infty\le d^{-\epsilon_1}$。以下所有 $O(d^N)$ 允许预定任意大 $N$，来自比 $L$ 大任意倍的访问深度和单镜的任意幂。各式默认用了上述模界。

## 第一份分解

以 $U=E[Z\mid\text{全部真角}]$ 表条件平均，定义
$$
      U'=U-\frac1{|J_{S_i}|}\sum_{v\in J_{S_i}}\vartheta_v U,
            \qquad
      X_l(H)= b^{3l} E_\mu[H\mid\partial Q_{r_{i+l}}]
                           \quad(H=U,U').
$$
两者均居中、反号偶。令 $j_0=i+h$，有精确分解
$$
    \mathcal P_{j_0:i} Z=\mathfrak A_{j_0}^* X_h(U)
          +\mathfrak A_{j_0}^i X_h(U') +\mathfrak I_{j_0} V_h
                                                                    \tag{2}
$$
以及
$$
 \begin{aligned}
      \|V_h\|_{j_0}+m_{j_0}(X_h(U))+m_{j_0}(X_h(U'))
                           &\le C b^{3h}m_*+O(d^N),\\
      \mu\!\left(\sum_c|V_{h,c}|+|X_h(U)|+|X_h(U')|\right)
                           &\le C b^{3h}M_1 .
 \end{aligned}                                                       \tag{3}
$$
模至多 $C b^{3h} M_\infty$。

事实上[整胞求和](../modulus/letter.md#梯度和反向条件期望)适用于真实链。每份平移后的 $Z$ 与终端所有字母至多在根共享私有数，若共享则全部支撑在根的严格内盒。将给定真角后的 $Z$ 与各根输出指标的协方差作一枚零和核，剩下的真角平均就是 $U$。在 $D_{j_0,i}$ 上对 $U$ 的平均准确等于在 $D_{j_0,*}$ 对 $U$ 的平均加在 $D_{j_0,i}$ 对 $U'$ 的平均，因 $S_i J_{b^h}+J_{S_i}=J_{S_{j_0}}$。两处各自投到相应中心的 $r_{j_0}$ 壁，所生的零和项按[单次换位](carrier.md#两种位移集合)合并到 $V_h$，并一起作 $\mathfrak Q_{j_0}$。这就给出 (2)，完整群平均保持各项等变。

全格一阶与模界由条件收缩直接得到。要给出自由一阶，所需的细输入均只在半径 $C S_i L^2$ 内，距投影壁的尺度比至少为 $c b^h/L^2$。对 $|Z|$ 积掉私有数后用[二阶起始式 (4)](../equator/remainder.md#一枚外部乘子)，对 $M_\infty$ 归一后得到 $m_{j_0}\le C m_*+O(d^N)$，同样适用于 $|U|,|U'|$。对私人修正中碰到根的各处，根的自由参考盒包含该处的四倍小盒及固定余量，先用所得小壁预测再按固定比例切盒。所有平移至多 $b^{3h}$ 份，故有 (3)。

## 位移差的低层

置 $a_l'=C_{i+l}^{-1}g_{i+l} X_l(U')$。对 $l\ge h$，
$$
 \boxed{\quad
        |a_l'|\le C\min\left\{b^{3l}M_1,\
                           b^{h-\zeta(l-h)}m_*\right\}+O(d^N).
             \quad}                                                 \tag{4}
$$
$\zeta>0$ 如[中心化偶传播 (4)](mobile.md#场模板及移动投影)。第一项只用真实边缘的一阶。对第二项，将 $U'$ 中全部位移移给 $g_{i+l}$，$J_{S_i}$ 中正负成对。故[整体平移二阶差 (3)](mobile.md#场模板及移动投影)给行上盖 $C b^{-2l}$。位移后的外测仍在 $r_{i+l}$ 壁外，故可先把 $U$ 投到该壁，得到
$$
       |a_l'|\le C b^l m_{i+l}(U)
                  \le C b^{l-(1+\zeta)(l-h)}m_*+O(d^N),
$$
最后用 (3) 与中心化偶传播。这里必须先平均微观格位使一次平移差消去。单个未经对称化的位移只能多给一个 $b^{-l}$，不足以支付整胞个数。


## 去掉每层新产生的低项

在 $l=h$ 以 (2) 为初值。对 $l\ge h$ 将 $X_l(U')$ 按真预测完整传递，$X_h(U)$ 以后只传高层，第二份记
$$
                    Y_l=R_{i+l:j_0} X_h(U),\qquad
                       a_l=C_{i+l}^{-1}g_{i+l}Y_l .
$$
在[两种平均的递推 (1)](carrier.md#两种位移集合)中，为使第二份只传高层，在每个 $j=i+l$ 先减去 $\mathfrak A_j^* f_j a_l$，对剩下的整体才做 $\mathcal P_j$。于是令
$$
    W_l=\mathfrak A_{i+l}^*Y_l+
                        \mathfrak A_{i+l}^i X_l(U')+
                        \mathfrak I_{i+l} V_l,\qquad
    V_{l+1}=B_j V_l+D_j^*(Y_l-f_j a_l)+D_j^i X_l(U') .
$$
有 $W_h=\mathcal P_{j_0:i} Z$ 和
$$
             W_{l+1}=\mathcal P_j(W_l-\mathfrak A_j^* f_j a_l).
                                                                    \tag{5}
$$
对 $0\le l<h$ 可置 $W_l=\mathcal P_{i+l:i}Z,\ a_l=0$，使 (5) 全段成立。这样不同起步时刻输出的低项都用同一份 $\mathfrak A_j^* f_j$。

存在 $\sigma,c>0$，对 (1) 的输入有
$$
 \boxed{\qquad
          |a_l|+\|W_l\|_{1+\sigma,M;q_{i+l}}
                       \le C_M d^{1+c} e^{-c l}
               \quad(0\le l\le C_* L).
           \qquad}                                                  \tag{6}
$$
$M$ 任意预定，层范数如[两份实际律的层权 (3)](../equator/overlap.md#实际假设和距离)。对只用模界的初端可用 $C_M d^{-C_1}e^{-c l}$，指数 $C_1,c$ 可独立于 $C_*$。

给出参数次序。在真壁的自由一阶中，(2) 的收缩即[高层式](mobile.md#场模板及移动投影)和 (3) 给 $m_{i+l}(Y_l)\le C b^{3h}\theta_0^{l-h}m_*+O(d^N)$。另一方面
$$
              X_{l+1}(U')=R_{i+l} X_l(U')
                              +A_{i+l} f_{i+l}a_l'.
$$
对末项用 (4) 的第二个界，按几何级数求和。再传 $V_l$，用二分之一的真壁收缩。可取 $\alpha>0$ 使
$$
   \|V_l\|_{i+l}+m_{i+l}(Y_l)+m_{i+l}(X_l(U'))
                           +|a_l|
        \le C b^{3h}e^{-\alpha(l-h)}m_*+O(d^N),\qquad l\ge h .      \tag{7}
$$
上面所有项上确界至多 $C_2^{l+1} M_\infty$，故用在实高度余项处均在 $d$ 的固定负幂内。全格下只看一阶，(3)、(5) 和各步的全格有界性还给
$$
        \|W_l\|_{1,q_{i+l}}+|a_l|\le C_2^{l+1}M_1 .                \tag{8}
$$
这里要对 $Y_l,X_l(U'),V_l$ 分开取全格一阶。$P_j$ 先以 $g_j$ 有界读原输入，私人项用条件收缩即得。

先取 $\theta>0$ 使 $\theta\log C_2<1/5$，在 $l\le\theta L$ 用 (8)。再取 $c_0,\epsilon_1$ 充分小使
$$
                  (3\log b+\alpha)c_0+\epsilon_1<\alpha\theta/4.
$$
在 $l\ge\theta L$ 用 (7) 和 $m_*\le d^{1-\epsilon_1}$。因而 (6) 的无层权一阶版本成立，留有严格的两处指数余量。对 $l\ge h$ 的空间截断，按[一次报告投影 (2)](carrier.md#两种位移集合)第 $n$ 层费用另有上盖 $C C_2^{l+1} M_\infty e^{-c' n}$。$l<h$ 时在 $n> C L^2$ 以后用[终端环](../relative/reverse.md#固定输入的空间层尾)同样给出。先以模界略提高矩，再在无层权估计和指数层尾间取一个充分小固定比例的插值。$l<h$ 的前 $C L^2$ 层只多付固定次多项式。于是得 (6)，$M$ 的变化不要求改动 $\sigma,c$。初端版本直接由 (7) 及模界同样证明。
