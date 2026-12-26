# 不要求中间半径合格的单根比较

**原格条件推导，待复核。** 三维最近邻铁磁 XY，临界点 $\beta_\chi$，零场全格取自由穷竭。不要求全格距收敛或柱曲率上界。以普通盒和作单位，
$$
     X_s=\sum_{i\in Q_s}G_\infty(i),\qquad
       u_s=X_s/s^3 .
$$
$G_\infty$ 是全格点积。这里 $u_s$ 替代[网格首入估计](grid.md)的轴值 $g_s$，字母 $X_s$ 表盒和。取充分大的固定整数 $L$。沿用该文的原格有限图、非负纵场 $h$、真实横路 $\mu=\mu_{xh,h}$、$F=F_{3s,0}$、本图撤场点积 $G$。定义 $A(s)\ge1$ 为最小常数使
$$
           \mu\{\text{命中 }Q_s\}
                        \le A(s) f G(x,F)/u_s,\qquad
       \max_{Q_{3s}}m_h\le f\le\sqrt{u_s},\qquad f>0 .              \tag{1}
$$
$Q_{Ls}$ 完整，$h$ 支在其外，$x$ 在外或边界上。对每个 $s$ 有 $A(s)<\infty$，按[固定尺度的首入证明](grid.md#纪录)。

## 局部要求与结论

取 $\alpha=2$。选若干半径 $t$，对每个 $t$ 要求以下性质，常数统一。下列 $V=F_{3t,z}$ 用作腿时各自独立取样。图在 $Q_{Lt}(z)$ 完整，该处以外可任意删弱，以下各核和普通桥均在此图取**零场**读数。

* 对每个 $i\in Q_{3t}(z)$ 和任一外根 $y\notin Q_{Lt}(z)$，
  $$
        E_{j\sim V}G(i,j)\le C u_t,\qquad
                     G(y,i)\ge c G(y,V).
                                                                    \tag{2}
  $$
* 记 $C_0$ 为荷矩，$p'$ 是普通桥 $\nu_{yv}$ 的末振幅。对 $y$ 如上和任一 $v$，有
  $$
       \int [G(V,V)-G^{p'}(V,V)]\,d\nu_{yv}
                      \ \ge\ c C_0(2V-y-v).
                                                                    \tag{3}
  $$
  只须在 $D=|v-z|_\infty\ge C_0' t$ 且 $G(V,v)\ge c_* G_\infty(\lfloor D/16\rfloor e_1)$ 时要求 (3)。$C_0'$ 可为任意预先固定的常数，$c_*>0$ 取下文所选的固定小数。

只要 **$t$** 满足 (2)、(3)，对每个 $s\ge K_0t$，写 $K=s/t$，则有
$$
       \boxed{\quad
       A(s)\le C\max\{K^6,\,K^{-1/(3\alpha)} A(t)\}.
       \quad}                                                       \tag{4}
$$
常数可依赖 $L,C_0'$ 和 (2)、(3) 的常数，不依赖 $s,t$。$K$ 可以随格距增长。未规定两尺度之间的二荷、普通四阶亏损或柱曲率。因此可直接下降 $K^{-1/6}$。

不要求 (2)、(3) 时，仍有
$$
                    A(s)\le C_L\max\{1,K^{-1}(X_s/X_t) A(t)\}
                    \qquad(s\ge K_0t).
                                                                    \tag{5}
$$
确实由[滑动红外 (1)](../../infrared/scale.md#结论与临界点)有 $u_s/u_t\le C/K$，故 $K_0$ 大时，较小尺度可以沿用同一 $f$。用步长 $t$ 的网格、中心在 $Q_{2s}$ 的半径 $t$ 盒覆盖。每条进入 $Q_s$ 的路至少碰到 $cK$ 座，各座的完整倍数都可用，三倍盒在 $Q_{3s}$ 内。由 (1) 对每座求和，三倍盒重数有界，故
$$
      cK\mu\{\text{命中 }Q_s\}\le C K^3 A(t) f G(x,F)/u_t .
$$
即为 (5)。

## 盒单位下的磁矩损失

若 $X_t\ge K^{-1/2}X_s$，则 (5) 已给 (4)。以下设 $X_t<K^{-1/2}X_s$。若 $A(s)>C_1K^6$，取图使 $X=G(x,F)>0$、$P=\mu\{\text{命中 }Q_s\}\ge A(s)f X/(2u_s)$。令
$$
         \mathcal L(p_0)=C_h(F-F)-C_h^{p_0}(F-F)
$$
表示从初图减到振幅 $p_0$ 的有场损失。由[有限图配偶 (4)](grid.md#共用的磁矩)，$\int\mathcal L(p_{\rm end})\,d\mu\le 4P u_s/A(s)$。取阈值 $c_1 K^{-6}u_s$，$c_1$ 充分小，$C_1$ 充分大。因而原路的命中部分至少有一半直到路末都未达阈值。

在未超过阈值的任一份振幅 $p_0$ 上，对 $z\in Q_{2s}$ 及 $V=F_{3t,z}$，仍有
$$
 \begin{split}
      0\le G(V,V)-G^{p_0}(V,V)&\le C u_s,\\
      |\{i\in Q_{3t}(z):G^{p_0}(i,F)<c u_s\}|
                           &\le K^{-2}|Q_{3t}(z)| .
 \end{split}                                                        \tag{6}
$$
首式是[普通损失比较 (5)](grid.md#共用的磁矩)的证明，只需 $f^2\le u_s$ 与概率密度比 $C K^3$。次式要注意未必有轴值下界。取 $l=\lfloor\rho s\rfloor$，$\rho>0$ 固定充分小，$Q_l(i)\subset Q_{3s}$。对 $j$ 在该盒中，有
$$
                  G(i,j)\ge G_\infty(i-j)-C u_s .
$$
确实在全格只保留未出 $Q_s(i)$ 的普通桥，出盒部分至多 $C u_s$，见[出盒比较 (1)](../amplitude/reach.md#将局域削弱的镜像误差推到更远的面)。保留部分删到当前图只增。由[滑动红外](../../infrared/scale.md)有 $X_l\gtrsim \rho^2 X_s$，因此
$$
      \sum_{j\in Q_l(i)}[G(i,j)-f^2]
                   \ge X_l-C l^3u_s\ge c_\rho X_s .
$$
按 $F$ 的原权读这些位置，以 $C_h(i-j)-C_h^{p_0}(i-j)$ 上盖余项。此差在 $V,F$ 上的平均至多 $C c_1 K^{-3} u_s$。这给出 (6)。

在选择某窗时，此窗大固定倍邻域完整。对每个这样的时刻，令
$$
 F'=F\mathbf1_{\{D\ge C_0't,\ G^{p_0}(V,v)\ge c_* G_\infty(\lfloor D/16\rfloor e_1)\}} .
$$
这是一个**不重新归一**的权，$D=|v-z|_\infty$。由 (6) 第二项及下述扣减，
$$
                         G^{p_0}(V,F')\ge c' u_s.                  \tag{7}
$$
近腿部分至多 $C_{C_0'}X_t/s^3$，因为全格普通行和 $X_{c t}\lesssim_c X_t$。其余删去的腿至多 $C c_* u_s$，因为
$$
     \sum_{v\in Q_{3s}} G_\infty(\lfloor |v-z|_\infty/16\rfloor e_1)
                 \le C X_s
$$
由[轴值位置比较 (3)](../../infrared/scale.md#自由态与两个方向的反射)，将位移逐坐标向零缩小 $64$ 倍取整，每个像点有固定重数。这样先取 $c_*$ 小，再取 $K_0$ 大，就得到 (7)。

## 用普通行和做 Gram 估计

按[首次接近 (6)](grid.md#每座网格盒的第一份前缀)选取小盒，累计权达到 $\delta K$ 时停选，用本页的阈值，$K=s/t$ 不必为整数。每座 $Q_t(z)$ 在其 $(L+1)t$ 盒的首入时刻选定。沿用该文的首入点 $y$、前缀权 $d\alpha_0,d\alpha_h$、带所有入选权的 $\int_*$ 和
$$
       a_z=G^{p_0}(y,V),\quad b_z=G^{p_0}(y,F),\quad
       B_z=\mu^{p_0}_{yh,h}\{\text{后段命中 }Q_t(z)\}.
$$
由本页准许的输入及纯几何覆盖证明，
$$
      B_z\le A(t) f a_z/u_t,\qquad
      \int_* B_z\,d\alpha_0\ge c_L KP,\qquad
      \int_* b_z\,d\alpha_0\le C_L KX .                             \tag{8}
$$
这里 $A(t)$ 用**指定**半径，不用此前所有半径的最大值。

将 $F'$ 用于下界，$i,j$ 是独立的 $V$ 样本，令 $B(i,j)=C_0^{p_0}(i+j-y-F')$，即对 $F'$ 标签作线性平均。由 (2)、(7) 和[定向数 Gram 下界 (10)](grid.md#在完整窗上用一次损失)，
$$
          c(a_z u_s)^2
           \le b_z E_{i,j}\big[G^{p_0}(i,j) B(i,j)\big].
$$
右侧的 $G^{p_0}(y,F')$ 已放大到 $b_z$。对 $F'$ 上逐个 $v$ 用[两尺度的使用](../column/pair.md#两尺度的使用)末尾的差向交换。以 $B_v(i,j)=C_0^{p_0}(i+j-y-v)$，由
$$
    B_v(i,j)G^{p_0}(v,w)
           \le B_v(i,w)G^{p_0}(v,j)+B_v(j,w)G^{p_0}(v,i)
$$
在 $w\sim V$ 上平均。$G^{p_0}(v,V)$ 按 $F'$ 的定义有下界，$G^{p_0}(v,i),G^{p_0}(v,j)$ 有同一轴值的常数倍上界，故
$$
            E_{i,j}\big[G^{p_0}(i,j) B(i,j)\big]
                                 \le C u_t E_{i,j} B(i,j)
$$
只用了 (2) 的普通行和。再用 (3) 逐标签上盖 $E B(i,j)$，得到
$$
    \int \frac{G^{p_0}(V,V)-G^{p'}(V,V)}{u_t}\,d\nu^{p_0}_{yF}
                 \ge c \frac{(a_z u_s/u_t)^\alpha}{b_z^{\alpha-1}}.
$$
这里只在 $F'$ 上用 (3)，将左侧增至 $F$ 时被积函数逐份非负。$b_z=0$ 时商按零计。

写 $Z$ 为[普通桥上的加权损失](grid.md#在普通桥上求和)，分母换为 $u_t$。按 (8) 和 Hölder，有
$$
 \begin{aligned}
      \int Z\,d\nu_{xF}
       &\ge c \left(\frac{u_s}{A(t) f}\right)^\alpha
                 \frac{(K P)^\alpha}{(K X)^{\alpha-1}}
        \ge c' K X \left(\frac{A(s)}{A(t)}\right)^\alpha .
 \end{aligned}                                                     \tag{9}
$$
停止以前用 (6)，只付 $C K u_s/u_t\le C'$。在停止时按 (6) 删去坏点，每窗至多再付固定倍 $K^{-2}$，由普通行和。停止以后的全部已选位置按[加权行和 (12)–(14)](grid.md#已知窗的加权行和)估计，只须把所用行和改成
$$
       \sup_i\sum_j d_j G_*(i,j)\le C t^3 u_t K^{2/3},
$$
其中 $0\le d_j\le C$、$\sum d_j\le C K t^3$。确实按 $r=\lceil t K^{1/3}\rceil$ 分内外，得 $C X_r\le C' K^{2/3} X_t$，用的是滑动红外。故 $\int Z\,d\nu_{xF}\le C K^{2/3} X$。结合 (9) 即得 (4)。

## 二荷纪录与空档

设 $0<\sigma<1$，$\mathcal R_\sigma$ 是[二荷增长纪录](../column/record.md#结论)，即 $Y_{2^n}/2^{\sigma n}$ 严格超过所有先前值的 $n$，其中 $Y_s=\sum_{Q_s}\langle z_0^2\bar z_j^2\rangle$。对所有充分大的 $n\in\mathcal R_\sigma$，该文 (1)、(3)、(5) 正给出 $t=2^n$ 的 (2)、(3)。允许仅要求另一端的点积达到指定轴值的一个很小固定倍数，正是为 (7) 作的安排。故
$$
       A(s)\le C_{\sigma,L}
          \max\{(s/t)^6,\,(t/s)^{1/6} A(t)\}\qquad(s\ge K_0 t).       \tag{10}
$$
充分小的 $\sigma$ 给一组正下密度指标。若改用[两个二荷近纪录](../column/pair.md)的 $t,r$，在那里的 $d_t/d_r$ 足够小且 $r/t$ 固定正下界的条件下，(10) 也适用于较大的 $t$，常数依赖这些参数。可以将这里的常数 $L$ 从一开始取得充分大，依赖于固定的 $\sigma$。

对 $n$ 记 $a_n=\log_2 A(2^n)$。取任意 $\delta<1/6$，令 $d_0$ 充分大。若 $m\in\mathcal R_\sigma$ 充分大，$n-m\ge d_0$，则
$$
                a_n\le
             \max\{7(n-m),\, a_m-\delta(n-m)\}.                    \tag{11}
$$
因此任取间距至少 $d_0$ 的纪录列 $m_0<m_1<\cdots <m_j$，有
$$
 a_{m_j}\le\max\left\{
   a_{m_0}-\delta(m_j-m_0),\,
   \max_{0\le i<j}\big[7(m_{i+1}-m_i)-\delta(m_j-m_{i+1})\big]
                 \right\}.                                         \tag{12}
$$
若 $n$ 为任意更晚的指标而 $n-m_j\ge d_0$，也可加入 $n$ 作为最后一步。若所有相邻纪录之间间距有界，便有 $\sup_s A(s)<\infty$。确实可先贪心抽取一个间距至少 $d_0$ 的子列，最大间距仍有界，最后取 $s$ 前面一枚倍率在固定区间 $[2^{d_0},C]$ 中的纪录。

反之，若 $a_n$ 很大，在 $n-a_n/7<m\le n-d_0$ 内每一个充分大的纪录 $m$ 都强制有 $a_m\ge a_n+\delta(n-m)$。在 $a_n$ 自己是全部过去最大值时，这个区间不含任何纪录。这里对于初始几个小指标可把它们视作没有纪录。只知道正下密度，尚不能排除这样的长空档。
