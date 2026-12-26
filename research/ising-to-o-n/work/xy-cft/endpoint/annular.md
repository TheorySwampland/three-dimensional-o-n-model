# 普通端点附近有限多个指定环的时间

**条件估计，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，记 $G$ 为全格点积二点，$X_s=\sum_{Q_s}G$，$a_s=X_s/s^3$，$b_s^2=\langle z_0^2\bar z_{se_1}^2\rangle$，$d_s=b_s/a_s$，$\Gamma_s=s^3 b_s$。这里假设[超一次普通历史](../pole/history.md)
$$
              X_s/X_R\le C(s/R)^{1+\alpha}
                     \qquad (1\le s\le R),\qquad \alpha>0 .        \tag{1}
$$
只在所取的有限多对半径上要求荷比降到小常数，不假设无高斯子列。使用[中间点换端](../arm/root.md)，将全部时间探针限在互不相交的环中，且允许真端点在小盒内移动。

## 结论

距离取最大范数。$Q_s(o)=o+Q_s$，$I_s(o)=Q_s(o)\setminus Q_{\lfloor s/2\rfloor}(o)$。固定两端 $x,y$ 和格点 $o$，以 $\mu_{xy}$ 记有限自由盒中总量为该盒复二点的普通桥，$T(I)$ 为其中的实际时间。存在 $C_0,c_0>0$，对充分小的 $\epsilon>0$ 取
$$
 \begin{gathered}
  100\ell_1\le |x-y|,\qquad 100(1+|x-o|)\le s_n,\qquad
  100s_j\le\ell_j,\qquad d_{\ell_j}\le\epsilon d_{s_j},\\
  \ell_j\le\epsilon^2 s_{j-1}\quad(2\le j\le n).
 \end{gathered}                                                     \tag{2}
$$
允许 $n=1$。则
$$
 \boxed{\quad
   \limsup_{\rm box}
     \mu_{xy}\left\{\sum_{j=1}^n T(I_{s_j}(o))/\Gamma_{s_j}\le1\right\}
        \le C_0 G(x-y)(e^{-c_0 n}+\epsilon).
      \quad}                                                       \tag{3}
$$
各常数只依赖模型及 (1) 的常数。特别，若在给定的内外半径间可以选到任意多对 (2)，则普通端点向外的桥以任意高概率至少有一环用时超过 $\Gamma_{s_j}/n$。这一项只用于把一条桥改成在小盒内结束的比较，仍需处理改端以前是否已经给足时间。

## 当前一环

由 (1) 和[二荷近纪录 (2)](../pole/history.md#结论)，$G\asymp a_s$ 于 $|z|\asymp s$，$b_s$ 固定倍可比，另有某个 $3/2<\rho<3$ 使
$$
             b_l/b_s\lesssim(s/l)^\rho,\qquad
             a_s/a_l\lesssim l/s,\qquad d_s/d_l\lesssim1
                                    \qquad (1\le l\le s).           \tag{4}
$$
用 $q$ 表当前平方振幅。$G_q(u,v),C_q(P),H^q_{uv}(i)=C_q(2i-u-v)$ 为相应图上的点积二点、整荷矩和三点，所有外腿都带 $\sqrt q$ 因子，重合的相反腿保留因子。用上标 $\infty$ 指全格原图，$A(q)=G_q(x,y)$，$A=G(x-y)$。

固定一对 $s=s_j,\ell=\ell_j$，$w=x+\ell e_1$，$I=I_s(o)$。对 $i\in I$ 有
$$
 \begin{aligned}
     G(i-w)&\asymp a_\ell,                 & H^\infty_{xw}(i)&\asymp a_\ell b_s,\\
     C_\infty(w+y-x-i)&\lesssim \epsilon a_\ell A,
                      & H^\infty_{yw}(i)&\lesssim A b_\ell .
 \end{aligned}                                                      \tag{5}
$$
第二行分别用[一端裂腿 (3)](../pole/history.md#结论)和[一枚远端 (2)](../../large-charge/onefar.md#结论)。第一行三点不需要整个区间的严格荷比降幂。确实[无穷远三角 (2)](../drift/cone.md#小锥和两端)将 $H^\infty_{xw}(i)/(G(i-x)G(i-w))$ 夹在 $t(i-x),t(i-w)$ 的差的绝对值及和之间，两个 $t$ 分别与 $d_s,d_\ell$ 可比，取 $\epsilon$ 充分小即可。

记
$$
  E_s(q)=|I|^{-1}\sum_{i\in I}
       \left[\frac{G(i-w)-G_q(i,w)}{a_\ell}
             +\frac{H^\infty_{xw}(i)-H^q_{xw}(i)}{a_\ell b_s}\right] .
$$
它非负且随削弱不减。在 $E_s$ 足够小时，(5) 第一行的两项在至少一半的 $i$ 处保留固定比例。用[两个有限图不等式 (2)](../arm/root.md#两个有限图不等式)，先由
$$
     G_q(x,w)G_q(i,y)\ge G_q(i,w) A(q)-C_q(w+y-x-i)
$$
得到 $G_q(i,y)\ge c A(q)-C\epsilon A$。再由
$$
     H^q_{xy}(i)G_q(i,w)\ge
                H^q_{xw}(i)G_q(i,y)-H^q_{yw}(i)G_q(i,x)
$$
得到 $H^q_{xy}(i)\ge c b_s A(q)-C\epsilon b_s A$，这里 $b_\ell a_s/a_\ell\le\epsilon b_s$。各上界只用 Ginibre 恢复原图。故总有
$$
  \frac1{\Gamma_s}\int T(I)\,d\mu^q_{xy}
             \ge c A(q)-C E_s(q) A(q)-C\epsilon A .               \tag{6}
$$
桥采用[一次实际时间 (3)](../../non-gaussianity/interior/damping.md#二点和一访)，故每点时间积分为相应三点的一半。

## 环外误差与收缩

用到
$$
                 \int T(I)^2\,d\mu^q_{xw}\lesssim a_\ell\Gamma_s^2 .
                                                                    \tag{7}
$$
说明[实际步数上占据 (1)](../amplitude/occupation.md#普通桥的二荷尺度与上占据)在 (4) 下的用法。该文估计步数的 $k$ 阶矩，所用[逐点最近距离界](../row.md)只要求 (4)。[多标记与一个远端 (4)](../../large-charge/onefar.md#固定倍率和多标记比较)只须 $b_l/b_s\lesssim(s/l)^\rho$ 且 $\rho<3$。所以互距及距端点至少 $\delta s$ 的 $k$ 枚步标计数仍至多为 $C_{k,\delta}G(x-w)\Gamma_s^k$。按该文分格递推时取 $k(3-\rho)>3$，边长缩小 $L$ 倍的项相对系数至多 $C_k L^{3-k(3-\rho)}$，取固定大 $L$ 即可。零场单实色开路乘二就是这里的普通桥，时间至多步数加一，由 Hölder 得 (7)。没有用到该文在全格距假设下另得的 $D_2\le3/2$。

按[根闭迹衰减 (1)](../../non-gaussianity/interior/damping.md)从外向内每环用速率 $\mathbf1_{I_{s_i}(o)}/\Gamma_{s_i}$ 运行固定小时间 $\lambda$。若当前用的环半径为 $S$，起态 $q$，运行 $t\le1$ 得 $q(t)$，则对本环 $S=s$ 或更早的 $S\ge100\ell$，有
$$
       \mathbb E_q E_s(q(t))\le
          E_s(q)+ C\sqrt t\,\min(1,\sqrt{\ell/S}).                  \tag{8}
$$
确实对 $u=x$ 或 $u\in I$，
$$
       \int T(I_S(o))\,d\mu^q_{uw}
                  \lesssim a_\ell \Gamma_S\min(1,\ell/S).
$$
$S=s$ 时用一枚远端上界并按 $b$ 的 (4) 求和。$S\ge100\ell$ 时每点的三点至多 $C a_S b_S$，而 $a_S/a_\ell\lesssim\ell/S$。这即给 $E_s$ 第一项的增量，第二项的增量至多为
$$
    \frac C{a_\ell\Gamma_s}\int T(I)
                (1-e^{-t T(I_S(o))/\Gamma_S})\,d\mu^q_{xw}.
$$
用 (7)、Cauchy 和刚证的一次矩即得 (8)。

先固定所选各环，取大自由盒使每个 $E_s(\mathbf1)\le\epsilon$。记环首图 $q_j$，$A_j=\mathbb E A(q_j)$。由 (2)、(8) 和几何求和，$\mathbb E E_{s_j}(q_j)\lesssim\epsilon$。在本环运行 $t\le\lambda$ 时，$A(q_j(t))\le A(q_j)$，所以
$$
 \mathbb E[E_{s_j}(q_j(t))A(q_j(t))]
                        \lesssim \epsilon A+\sqrt{\lambda} A_j .
$$
以 (6) 积分，利用 $A$ 在本环的平均损失为时间积分，得到
$$
          (1+c\lambda) A_{j+1}
            \le (1+C\lambda^{3/2}) A_j + C\epsilon\lambda A .
$$
取小的固定 $\lambda$，故 $A_{n+1}\le C A(e^{-c_0 n}+\epsilon)$。该末项是原桥乘 $\exp[-\lambda\sum_j T(I_{s_j}(o))/\Gamma_{s_j}]$ 的质量，给出 (3)。
