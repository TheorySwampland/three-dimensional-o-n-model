# 宽纪录上有号报告传递逐格任意标记

**研究推导，待复核。** 将[粗糙标记初值](rough.md)接到[有号报告的短步](../forecast/return.md)。在整盒保留自由磁腿，不要求空间光滑、支持间隙或共同的剩余色轴。恢复半径时只用前四级标记及两枚自由腿，误差的额外正幂可不依赖标记数。

## 报告

三维最近邻零场单位球面、固定有限整数 $N\ge3$，偶周期磁化率端点先取该温度的周期热力学极限 $\pi$。假设 W，沿 $3/2<\rho<2$ 的宽二荷纪录。取[大盒的磁单位](../forecast/spaced.md#结论) $Y,K,v,\eta,n$。固定一根时间色轴 $e$，本页的 $A$ 包含时间色的负号，
$$
           U=(-\mathrm iY^e,Y^\perp),\qquad
          A=\pi UU^\top=K\otimes\operatorname{diag}(-1,1,\ldots,1).
$$
给定实报告矩阵 $B$，$Q=B^\top B$，假设
$$
             \sup_i\sum_j |Q_{ij}|\le C,\qquad
          \Gamma_t=I+t B A B^\top,\qquad \Gamma_1\succeq c I
                      \quad(c>0).                                   \tag{1}
$$
此处 $i,j$ 同时含位置和颜色。再要求乘 $\exp(-t U^\top Q U/2)$ 后，关于 $U$ 的指数母函数仍有原实锥的稳定多项式逼近，$0\le t\le1$。

以下几类 $Q$ 及任意有限和可以使用，仍须满足 (1)。

* 任意逐点半正定色块，不要求不同格点协调。每个色块拆成实行的外积。类空行用[逐点 Lorentz 变换](../blocktilt/boost.md#实锥)，类时或零方向的行可先整体反号使其在闭未来锥内。
* 任意 $a a^\top$，其中 $a$ 在每处均为闭未来锥向量。这里可跨越不同位置。确实在原实锥变量中只作用 $\exp(-t\partial_a^2/2)$，这是[波算子](../../continuity/cone-heat.md#陈述)的无空间方向情形，也可先用 $(1-t\partial_a^2/(2l))^l$，分解为沿闭锥方向的实一次因子。各项可和原图微分作用一起做，取极限按[球面微分指数的支配](../../continuity/cone-source.md#传到整个积分)。

在实高斯律 $\gamma_t=\mathcal N(0,\Gamma_t)$ 中抽 $y$，写
$$
 \begin{gathered}
       W_{t,y}=\exp\{\sqrt t\,y^\top B U-t\, U^\top Q U/2\},
       \qquad \pi_{t,y}J=\pi[J W_{t,y}]/\pi W_{t,y},\\
       m_t=\sqrt t\,A B^\top\Gamma_t^{-1}y,\qquad
       C_t=A-t A B^\top\Gamma_t^{-1} B A,\\
       T_j(t)=\left.\partial_z^{\otimes j}\right|_0
           \pi_{t,y}\exp\{z^\top(U-m_t)-z^\top C_t z/2\}.
 \end{gathered}
$$
零分母任定。报告的线性项是实锥变量的实平移。用此有号表不需要它定义一个正概率。

## 结论

给定复色标记 $|F_i|\le L_0 v_i$，令
$$
       g_t=(I+t Q A) F,\qquad
       l_F(s)=\pi\exp\{s F^\top U-s^2 F^\top A F/2\}.
$$
存在 $r,a>0$，与次数无关。对固定 $k\ge0$ 有
$$
 \boxed{\quad
   \left(\sum_{j\ge0}\frac{r^j}{j!}
        \left\|T_{k+j}(t)[g_t^{[k]},\cdot^{[j]}]
                  -\mathbf1_{\{j=0\}}l_F^{(k)}(0)\right\|_{\rm HS}^2
                          \right)^{1/2}
                 = O_{\Pr}(\eta^{k+a}) .
       \quad}                                                       \tag{2}
$$
这里及以下按 $\gamma_t$ 取概率界。标记、报告与 $0\le t\le1$ 可以随格距确定选取。还可将右边解释为以至少 $1-C_k\eta^a$ 的概率被 $C_k\eta^{k+a}$ 所界，允许再统一缩小 $a$。对前 $k$ 个槽极化可使用不同的确定标记。特别
$$
 \boxed{\begin{aligned}
    \frac{\pi W_{t,y}}{(d\gamma_t/d\gamma_0)(y)}
        &=1+O_{\Pr}(\eta^a),\\
    \left.\partial_s^k\right|_0
       \log\pi_{t,y}\exp\{s g_t^\top(U-m_t)-s^2 g_t^\top C_tg_t/2\}
        &=\left.\partial_s^k\right|_0\log l_F(s)
                              +O_{\Pr}(\eta^{k+a})\quad(k\ge1).
 \end{aligned}}                                                     \tag{3}
$$
第二式直接对 (2) 在 $j=0$ 取固定次形式对数，因 $l_F^{(l)}(0)=O_l(\eta^l)$。有 $C_t g_t=A F$。也可以先指定后验列 $|g_i|\le L_0 v_i$，再取
$$
                  F=(I+t Q A)^{-1}g
                         =g-t B^\top\Gamma_t^{-1}B A g .             \tag{4}
$$
若实 $g$ 是闭未来锥方向，由后验实根性得到确定的必要条件
$$
              \kappa_{2l}^\pi(F^\top U)
                    \le C_l\eta^{2l+a}\qquad(l\ge2).
                                                                    \tag{5}
$$
确实实际后验沿实锥方向的一元对数导数在偶次为实根倒数相应幂和的负倍数，先对逼近多项式再取极限。选一份满足 (3) 的非零配分记录即可。这里的四阶直接适用。

## 操作空间

由 (1) 有 $\|Q\|_{\rm op}\lesssim1$，$\Gamma_t\succeq\min(c,1)I$。按[全程协方差界 (2)](../forecast/complex.md#留下每阶的匹配-wick-误差)，
$$
           \|C_t\|_{\rm op}+\|C_t-A\|_{\rm HS}\lesssim1 .
$$
这只用 $A$ 的四阶 Schatten 范数有界。

记 $T=t Q A$，则 $I+T$ 及其逆在二阶空间的范数均有界，在逐点范数 $\|x\|_*=\max_i |x_i|/v_i$ 中也有界。前向用逐行绝对和。对逆用
$$
                 (I+T)^{-1}=I-T+T^2(I+T)^{-1}.
$$
要看 $T^2$ 从二阶空间到逐点范数有界，将计数列乘 $\sqrt n$，换到每点质量 $1/n$ 的体积测度。$Q$ 由行列和在所有 $L^p$ 上有界。$A$ 的差核上界 $d^{-\rho}$ 在 $L^{4/3}$ 有界，故按 Young 从 $L^2$ 到 $L^4$，再从 $L^4$ 到 $L^\infty$ 均有界。于是 (4) 确实满足原标记界，至多差一个固定因子。

## 短步及恢复

在 $t=0$，(2) 来自[粗糙磁标记 (1)](rough.md#结论)，将时间色乘回相位即可。下面用三项事实控制步长与幂。每次只需固定有限多个次数，不同时对所有次数取概率事件。

第一，若 (2) 已在某个 $t$ 以半径 $r$ 成立，则在 $t+s$ 可先取 $r'=r/4$。沿用[一步 Hermite 恒等式](../forecast/signal.md#恒等式)与[短步的 Parseval 估计 (4)](../forecast/return.md#短步只消耗一部分半径)，记
$$
     \Gamma'=I+s B C_t B^\top,\qquad
     D=\sqrt s\,(\Gamma')^{-1/2}B,\qquad H=I-C_tD^\top D .
$$
有 $H^\top g_{t+s}=g_t$。只要 $\Gamma'\succeq3I/4$ 且 $r'\|H\|^2+\|D\|^2\le r$，输出尚未除新一步配分时，(2) 左侧以 $r'$ 取平方对新噪声积分，至多为旧左侧的平方。$s$ 的上限只需依赖 $r$ 和全程算子界。若旧步的确定界为 $C_k\eta^{k+a}$，例外概率为 $C_k\eta^a$，则条件 Markov 给出新步以 $a/2$ 替换 $a$ 的同型界。先用 $k=0$ 得到新一步配分相对新高斯密度为 $1+O(\eta^{a/2})$，允许除回。各步密度比相乘给出 (3) 首式，见[一次再报告](../forecast/complex.md#一次再报告)。

第二，在短步末端已取得某个半径 $r'$ 及额外幂 $a'>0$，以下仍将该点记作 $t$。证明存在与 $r',a'$ 无关的 $R_0>0$，在 (2) 左侧将 $r$ 换为 $R_0$ 后，有
$$
                       C_k\eta^k(1+L)^{2k},\qquad
                      L=\log(1/\eta)                                \tag{6}
$$
的上界，例外概率至多 $C_k\eta^{a'}$。按[严格锥方向的极化](../forecast/bent.md#用一个严格锥方向作极化)，用 (4) 先给定 $g=g_t$，要求在每处 $g_i^0-|g_i'|\ge c_*v_i$ 且 $|g_i|\le C_*v_i$，$g_i'$ 表空间色。足以在 $v\otimes e$ 附近一个固定小实盒内用这些 $g$，然后对一般的复窗取固定阶系数。只用标记次数 $0,\ldots,4$ 的短步界，即使 $k>4$ 也不增加所需次数。

写 $\nu=\pi_{t,y},\ X=g^\top U$，令 $Z_i$ 是固定闭锥基上的单腿，仍用计数单位。以下在上述低阶估计的共同事件上。将 $r'$ 版 (2) 固定次数取形式对数，得到
$$
 \begin{gathered}
    \nu X-g^\top m_t=O(\eta),\quad
    \kappa_2^\nu(X)-g^\top C_tg=O(\eta^2),\quad
    \kappa_l^\nu(X)=O(\eta^l)\quad(l=3,4),\\
    \|\nu U-m_t\|_2+\|\operatorname{Cov}_\nu(U)-C_t\|_{\rm HS}
                  \le 1,\\
    \|\kappa^\nu(U,X)-A F\|_2\lesssim\eta,\qquad
    \|\kappa^\nu(U,X,X,X)\|_2\lesssim\eta^3,\\
    \|\kappa^\nu(U,U,X)\|_{\rm HS}\lesssim\eta,\qquad
    \|\kappa^\nu(U,U,X,X)\|_{\rm HS}\lesssim\eta^2 .
 \end{gathered}
$$
这里可在格距充分小时丢掉误差项的额外幂，将常数取得与 $r',a'$ 无关。

在[两份实平方 (3)](../forecast/factor.md#求平方和)取
$$
       l_i=-\kappa^\nu(Z_i,X),\qquad
       q_i=-\kappa^\nu(Z_i,X,X,X)/6.
$$
两者非负。严格锥余量使 $\sum_i v_i q_i\lesssim-\kappa^\nu_4(X)$，因从 $X$ 扣去一小倍各基腿的 $v$ 加权和仍在未来锥内。$l$ 的主项由 $-A F$ 换基得到，逐项模至多 $C v_i$。于是
$$
     \sum_i l_i q_i\lesssim \eta^4+\eta\|q\|_2\lesssim\eta^4.
$$
所引实平方估计适用，故在 $|u|\le c_1/\eta$ 内按 $e^{uX}$ 倾斜后，均值与 $m_t+u C_tg$ 的差、协方差与 $C_t$ 的差均在二范数内有界。标量
$$
       \nu\exp\{u(X-g^\top m_t)-u^2 g^\top C_tg/2\}
$$
及倒数在缩小后的盘内也有界，由实根倒数四次和及前三阶估计得到。所有界可以在各步用同一常数。

取
$$
       V_j(u)=\left.\partial_z^{\otimes j}\right|_0
           \nu\exp\{(u g+z)^\top(U-m_t)
                        -(u g+z)^\top C_t(u g+z)/2\}.
$$
在上述实区间上，重新归一的泛函有实稳定性。[允许平方可和扰动的 Wick 界](../forecast/weight.md#结论)及补回两份有界误差给
$\|V_j(u)\|_{\rm HS}\le C^{j+1}\sqrt{j!}$。在复盘上对未重新倾斜的 $\nu$ 用[交错大圆 (1)](../forecast/dense.md#结论)，有同一型界另乘 $\eta^{-j}$。实际协方差的假设由全程 $C_t-A$ 的平方和和低阶事件给出，无须 $m_t$ 有统一范数。于是[实区间取系数 (3)](../forecast/interlace.md#从实区间取固定系数)给
$$
       \|V_j^{(k)}(0)\|_{\rm HS}
             \le C_k C^{j+1}\sqrt{j!}\,\eta^k(1+L)^{2k}.
$$
极化后选固定 $R_0$ 使级数可和，即得 (6)。在 $j=0$ 扣掉 $l_F^{(k)}(0)$ 也保持该界。

第三，取固定 $r\le R_0/4$ 且足以用于初值。在 $r'=r/4$ 与 $R_0$ 的加权平方和之间用 Cauchy，可恢复半径 $r$。小半径有额外幂 $a'$，大半径只付 (6) 的对数，故恢复后可保留 $a'/3$。所需步长及半径不依赖已保留的幂，固定有限步后仍有统一正幂。这证明 (2) 及所述例外概率界。
