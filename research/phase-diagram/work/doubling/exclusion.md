# 同址多枚标签的排斥过程与首根差商

研究推导，待复核。沿用[同址跳率](jump.md)，取 $N\ge2$ 的完整有限球面图，$\alpha=N/2$。只改变点 $i$ 的辅助高斯单轴方差 $d=C_{ii}$。以下 $v_b$ 仍是槽 $b$ 的单球面根参数，同一点各槽的 $v_b$ 两两不同。记 $\mathcal I_i$ 为点 $i$ 的全部槽，$j(b)$ 为槽 $b$ 所在点。记
$$
       M_{bc}=\frac{2(v_b+v_c)}{(v_b-v_c)^2},\qquad
       K_{bc}=\frac{4 v_c}{(v_b-v_c)^2}
         \qquad(b,c\in\mathcal I_i,\ b\ne c).
$$
选择的 $d$ 不改变物理参数。下面的链不是原模型的变温演化。

## 同号标签与空槽

在[单槽式 (1)](vacancy.md#从独立的二次因子开始)中给每枚因子独立的两荷均值 $p_b,q_b$。这里 $q_b$ 暂时只用作均值变量，不作空槽率。以 $\zeta_j=Y_j^1+\mathrm iY_j^2$ 记高斯平面坐标，因子为
$$
        Q_b=v_b+(\zeta_j+p_b)(\bar\zeta_j+q_b)
                                 +\sum_{l=3}^N (Y_j^l)^2,\qquad j=j(b).
$$
积掉高斯所得函数记为 $\mathcal F$。所有 $p_b=y,\ q_b=1$ 时按总荷平衡得到 $F(y)$。除下面明确求导的有限处外，各槽均取这些值。无穷乘积的操作仍按[完整乘积的支配](vacancy.md#温度与极限)理解。

取互不交的有限集 $A,B\subset\mathcal I_i$。在每个 $a\in A$ 作一次 $\partial_{p_a}$，在每个 $b\in B$ 将 $Q_b/v_b$ 换成一。用 $P_{A,B}$ 表示所得积分除以不带标签的 $F$。也可固定 $F$ 的任一简单根 $-s$，改为在该处取留数，即将积分在 $-s$ 的值除以 $F'(-s)$。两种情形下，均有
$$
 \boxed{\begin{aligned}
   \partial_d P_{A,B}={}&
       \sum_{a\in A,\ c\notin A\cup B} M_{ac}
                     (P_{A-a+c,B}-P_{A,B})\\
     &+\sum_{b\in B,\ c\notin A\cup B}
                   (K_{cb}P_{A,B-b+c}-K_{bc}P_{A,B}) .
 \end{aligned}}                                                      \tag{1}
$$
新槽 $c$ 只在 $\mathcal I_i$ 中取。即第一类标签按 $M$ 跳，第二类按 $K$ 跳，均不得跳到任一类已占的槽。只取第一类时，实场的 $P_{A,\varnothing}$ 非负，首根的留数也非负，固定 $|A|$ 的和有限且与 $d$ 无关。因此只要和不为零，归一后真是可数集上的排斥过程。只取第二类时，实场 $P_{\varnothing,B}$ 是所指定各槽都空的概率，(1) 此时并不要求对全部 $B$ 求和有限。

### 微分计算

令 $D=A\cup B,\ k=|D|,\ m=|A|$，写
$$
       f_D(u)=\Phi(u)\prod_{b\in D}\frac1{u+v_b},\qquad
       \mathcal L=2u\partial_u^2+2\alpha\partial_u .
$$
在共同平面均值 $\sqrt y\,e$ 处，$P_{A,B}$ 的分子在本点用
$$
           y^{-m/2}(w_1-\mathrm i w_2)^m
                 \left(\prod_{b\in B} v_b\right) f_D(w\cdot w)
$$
替代 $\Phi(w\cdot w)$，$w=Y_i+\sqrt y\,e$。这由两荷反向伸缩即得，$y=0$ 用延拓。多项式因子调和，故高斯热作用在 $f_D$ 上为 $\mathcal L+2m\partial_u$。首先
$$
      (\mathcal L+2k\partial_u-2)f_D=
            \sum_{b\in D,\ c\notin D}
                        M_{bc}(f_{D-b+c}-f_D).                     \tag{2}
$$
确实记 $r_b=u+v_b$，对 $\Phi=f_D\prod_{b\in D}r_b$ 用乘积法则及 $\mathcal L\Phi=2\Phi$，得左端除以 $f_D$ 为
$$
    \left(2k-4u\sum_{b\in D}\frac1{r_b}\right)
             \sum_{c\notin D}\frac1{r_c}
       -2\alpha\sum_{b\in D}\frac1{r_b}
       -4u\sum_{\{b,b'\}\subset D}\frac1{r_b r_{b'}} .
$$
用[根差和 (3)](jump.md#单球面的微分)把 $2\alpha/r_b$ 换成
$\sum_{c\ne b}4v_b/[r_b(v_c-v_b)]$。$D$ 内部每对的两项恰与末项抵消。剩下每个 $(b,c)$ 的读数为 $-2(v_b+v_c)/[(v_c-v_b)r_c]$，得到 (2)。

改回 $m$ 时，每个 $b\in B,c\notin D$ 还应扣 $2/r_c$。这将该对读数改为
$$
      \frac4{(v_c-v_b)^2}\left(v_c\frac{r_b}{r_c}-v_c\right).
$$
乘回 $\prod_{b\in B}v_b$ 后，新增入项系数正是 $4v_b/(v_c-v_b)^2$。这证明 (1)。共同因子中的 $-2$ 已扣掉未归一配分的导数。同样计算可先在 $d>0$ 作，再到 $d=0$，见[任意本点方差](jump.md#任意本点方差)。固定 $k$ 时总跳率一致有界，只有第一类时各项在复紧集上未除配分的模至多为 $C_k\prod_{a\in A}v_a^{-1}$，故可分别在实场和小圆积分下求和。

### 首根处的正性

有限截断的两荷多项式有非负系数，并与[两荷源稳定逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)一样，固定 $q_b=1$ 后在各 $p_b$ 的开上半平面无零点。直接从[多一根辅助轴](vacancy.md#多一根辅助轴)的波算子得到锥性质，非负系数由两种荷配对及其余实高斯配对。对每一处 $\partial_{p_a}$ 逐次微分，沿全一方向的最大根不会向右移动。于是每个非零偏导在首根处非负，见[首根的概率表 (4)](../../../ising-to-o-n/work/phase-diagram/first.md#三首根处的一张概率表)的证明。取完整乘积时，首根及项的导数按复紧集收敛传递，$F'(-s)>0$。这只用于第一类标签，未用删去任一槽后首根增大的猜想。

## 同一点的两次差商

固定首根 $-s$，下式所有导数均在 $p=-s\mathbf1,q=\mathbf1$ 取值。记
$$
  \mu_b=\mathcal F_{p_b}/F',\quad
  D_{bc}=\mathcal F_{p_b p_c}/F',\quad
  B_{bc}=\mathcal F_{p_b q_c}/F',\qquad
  T_{bc}=\alpha B_{bc}+(\alpha-1)sD_{bc}.
$$
$F'$ 表示 $F'(-s)$。再以 $c_b$ 表示[空槽率的留数](vacancy.md#多一根辅助轴)，故 $B_{bb}=c_b/v_b$，$D_{bb}=0$，$\mu_b$ 正是 (1) 中第一类单槽留数。对 $b\in\mathcal I_i$ 定义
$$
               U_b=\mu_b+2\sum_j C_{ij}\sum_{l\in\mathcal I_j}D_{bl}.
$$
对同址不同槽有
$$
 \boxed{\begin{aligned}
       D_{bc}&=\frac{U_b-U_c}{v_c-v_b}\ge0,\qquad
       T_{bc}=\frac{c_c-c_b}{v_c-v_b},\\
       c_b&=s\mu_b-2\sum_j C_{ij}\sum_{l\in\mathcal I_j} T_{bl}.
       \end{aligned}}                                               \tag{3}
$$
特别 $U_b$ 非负且按 $v_b$ 不增。视为平方和算子时，两式使用相反的差商方向。还有
$$
               \sum_{b,c\in\mathcal I_i}D_{bc}
                        =\alpha\sum_{b\in\mathcal I_i} U_b/v_b,
         \qquad
               \sum_{b,c\in\mathcal I_i}T_{bc}=0 .                   \tag{4}
$$
最后的零也由真实球面在一点上的平方长度固定得到。

事实上暂以方括号表示高斯积分乘完整权后除以 $F'$，保持在该根，取两个均值都为 $\sqrt y=\mathrm i\sqrt s$，令 $w_j=Y_j+\sqrt y\,e$，$\eta_j=w_{j1}-\mathrm i w_{j2}$。按两荷伸缩，
$$
    \mu_b=[\eta_i/(\sqrt y Q_b)],\qquad
    U_b=[\eta_i^2/(y Q_b)] .
$$
第二式由高斯分部，用 $(\partial_{Y_i^1}-\mathrm i\partial_{Y_i^2})\eta_i=0$，再扣掉 $b$ 的因子即可。$D_{bc}$ 对不同槽是 $[\eta_i\eta_{j(c)}/(yQ_b Q_c)]$。因此用 $1/Q_b-1/Q_c=(v_c-v_b)/(Q_b Q_c)$ 立即得到第一式。相同计算表明更高同号导数是
$[\eta_i^k/(y^{k/2}Q_b)]$ 的 $k-1$ 阶差商乘 $(-1)^{k-1}$，每阶都要相应改变分子。

对不同槽，横向轴等价给
$$
           T_{bc}=[w_i\cdot w_{j(c)}/(Q_b Q_c)] .
$$
若同址，直接是 (3) 的第二式。最后因 $[1]=0$，
$$
             c_b=[v_b/Q_b]=-[w_i\cdot w_i/Q_b].
$$
对后者的一份 $w_i$ 作高斯分部，均值项是 $-y\mu_b$。作用在另一份 $w_i$ 上给 $-N C_{ii}B_{bb}$，作用在各未删槽上给 $-2 C_{ij}T_{bl}$。这就是 (3) 末式。(4) 对 $b,c$ 两两合并并用根差和即可。交换求和时可先对同点根差取绝对值，由 (3) 所引平方和及 $\sum_b v_b^{-1}<\infty$，有
$\sum_{c\ne b}|v_c-v_b|^{-1}\le C$
一致成立。确实 $v_c\le2v_b$ 的项用 Cauchy 与 $\#\{c:v_c\le2v_b\}\le C v_b$，其余用 $2/v_c$。而 $U_b,c_b$ 对固定图均为 $O(v_b^{-1})$。

(3) 仍包含异址的 $T$，不能只保留同址约束就把第一根的温度速度定号。
