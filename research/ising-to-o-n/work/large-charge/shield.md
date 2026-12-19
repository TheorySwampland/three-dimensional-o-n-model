# 用中段正场吸收普通边的任意减弱

在三维最近邻 XY 的 $\beta_\chi$，采用[中段切割](mark.md)的记号。$T=\mathcal T_R$ 为原自由侧壁柱长 $L=2R+2$ 的纪录曲率，$n=2\lfloor R/2\rfloor$，$W=W_{\lfloor R/8\rfloor}$，$E_q(J)$ 使用同一截面 $B_R$ 的真实传递核。记 $K_h$ 是全格齐次纵场的横向核，
$$
 \rho(h)=\tfrac12 h^2\sum_x x_1^2 K_h(0,x),\qquad
 A(h)=hM(h),\qquad Q(h)^2=\rho(h)^3/A(h).
$$
所有含 $h$ 的全格量先取正场自由穷竭。

## 定理

存在仅依赖模型的 $c_0,c,C>0$。对充分大的纪录半径，任取 $h>0$ 满足 $R\rho(h)\le c_0T$。在每层的横边和通往下一层的时间边上任意取 $\Delta_e\in[0,\beta_\chi]$，沿时间重复 $J_e=\beta_\chi-\Delta_e$。有
$$
 \boxed{\quad
 \max_e\Delta_e\le c\,h/W
 \quad\Longrightarrow\quad
 t_n(J)\ge T/2,\qquad
 R E_q(J)\le C q\qquad(1\le q\le\lfloor T\rfloor).
 \quad}                                                               \tag{1}
$$
这里 $t_n(J)$ 仍是**零场**柱的同类固定端角曲率。减弱可覆盖全部边，无须额外限制减量之和。

具体地，写
$$
 N=\max\{1,\ \sup_{1\le R^3 A(h)\le\max(1,T^3)}Q(h)\},
 \qquad D=1+\log_+^2(T/N).
$$
则 (1) 的结论无条件地在下述范围成立
$$
 \boxed{\quad
 \max_e\Delta_e\le
 \frac{c}{R^2}\max\left\{1,\ (T/N)^{7/3}D^{1/6}\right\}.
 \quad}                                                               \tag{2}
$$
若另有 $Q(h)$ 在零附近有界，则可取
$$
 \max_e\Delta_e\le c\,R^{-2} T^{7/3}\log^{1/3}(2+T).                  \tag{3}
$$
常数可另依赖所假设的上界。对照[双层增压 (5)](../lee/overlap.md)，其在较弱磁化假设下给出的温度幅度为 $cT^{2/3}/R^2$。在 $Q$ 有界的共同适用范围，(3) 将该幅度扩大了 $T^{5/3}\log^{1/3}(2+T)$ 倍。这里未假设温度质量指数。

## 把普通边响应付给新增源

取原柱中间的 $I=[a,a+n]\times B_R$，$a=\lfloor(L-n)/2\rfloor$。原两端删去后形成标签 $u,v$，在第一层与倒数第一内层上各为 $\beta_\chi$。设 $w=h\mathbf1_I$。只在两端都属于 $I$ 的普通边上取耦合 $\beta_\chi-s\Delta_e$，其中 $0\le s\le1$。以 $K^{(s)}$ 表示此时背景 $u+v+w$ 的横向核。定义
$$
 F(s)=u^\mathsf T K^{(s)}v,\qquad
 B(s)=u^\mathsf T K^{(s)} w .
$$
由[相位单调性](../lee/phase/rayleigh.md)，在 $s=0$ 把新增场接到右标签，
$$
 T\le F(0)+B(0).
$$
对所有 $s$，先去掉 $v$ 放大横向核，再把减弱的边补回，用两标签曲率的单调性得
$$
 B(s)\le T_{\rm orig}(u,w)
 \le \frac{C T}{1+\log_+^2(T/(R\rho(h)))}.                           \tag{4}
$$
这里中间项只留 $u,w$。为证末步，把 $I$ 分成绝对有界数目的小片，每片在以其内一点为中心、半径 $r=\lfloor R/64\rfloor$ 的立方体内。对每片去掉别片的场以放大横向核。$u$ 全在同心半径 $4r$ 的盒外，补足侧壁和缺边，将盒外全锁到 $u$ 的标签，只会增大该片的两标签曲率。用[混合扭角 (1)](arm.md)，并利用 $\mathcal T_r\le T$ 及 $x/(1+\log_+^2 x)$ 不减，得到 (4)。选 $c_0$ 足够小可使 $B(s)\le T/4$，从而 $F(0)\ge3T/4$。

[标记一步 (4)](mark.md)现在保留前段的实际读数 $U=K^{(s)}u$。在 $I$ 上，仅有右端源时的磁化至多 $W$。故
$$
 -F'(s)\le W\sum_{ij\subset I}\Delta_{ij}(U_i+U_j)
 \le 6 W\max_e\Delta_e \sum_{i\in I}U_i
 =6\frac{W\max_e\Delta_e}{h}\,B(s).                                  \tag{5}
$$
最后一步来自新增场在整个减弱区恰为 $h$。在此先用同一个 $B$ 约束加场损失，再用它约束减弱损失。积分即得 $F(1)\ge T/2$。删掉 $w$ 使横向核上升，之后把 $I$ 两端分别锁到原左右标签，恰得到 $t_n(J)\ge T/2$。再按[中段切割](mark.md)末节取谱即得 (1)。特别地，论证未要求带有三个标签的 $F(s)$ 单调。

## 从有限场窗读出温度幅度

先注意，由[直接切割 (2)](mark.md)、$|\mathscr E|\le C R^2$ 和 $W^2\lesssim T/R$，总有 $c/R^2$ 的幅度。因此只须处理 $T/N$ 足够大。取固定 $\delta\in(0,c_0)$ 及两个场
$$
 R^3 A(h)=\delta^3 T^3/N^2,\qquad R^3 A(h_*)=T/D.
$$
如[正场体积 (5)–(7)](volume.md)，二者属于定义 $N$ 的区间。由[临界零剩余刚度](../continuity/onset.md)和[主文 (7)](proof.md)有 $T/R\to0$，故两场都趋零，临界红外界给 $M(h)^2\le C\rho(h)$。从而
$$
 R\rho(h)\le\delta T,\qquad
 h=\frac{A(h)}{M(h)}\ge c\frac{T^{5/2}}{N^2 R^{5/2}} .
$$
对 $W$ 用较小场 $h_*$。按[混合扭角 (2)](arm.md)，以 $r=\lfloor R/40\rfloor$ 及 $W\le W_{5r}$ 代入，因 $R\rho(h_*)\le N^{2/3}(T/D)^{1/3}$，得到
$$
 W\le C M(h_*),\qquad
 W^2\le C R^{-1}N^{2/3}(T/D)^{1/3}.
$$
因此 $h/W\ge c R^{-2}(T/N)^{7/3}D^{1/6}$。由 (1) 得 (2)。若 $Q$ 在零附近有界，由 $T=o(R)$ 可知所有大半径的 $N$ 一致有界，即得 (3)。

## 反向限制与缺口

记 $m_{\rm ax}(\beta)$ 为全格自由态零场 $-\limsup_{j\to\infty}j^{-1}\log G_\beta(je_1)$。若 $T\ge1$，取所有边减量同为 (2) 右端与 $\beta_\chi/2$ 的较小者 $s$，有
$$
 m_{\rm ax}(\beta_\chi-s)\le E_1(\beta_\chi-s;R)\le C/R.                 \tag{6}
$$
第一步是将柱点积增边至全格，固定截面后先送时间距离趋于无穷。柱的一荷首态和单点相位乘真空有正重叠。若有严格的亚临界指数衰减，则 (6) 及温度单调性已迫使 $s\to0$。

例如，在 $Q$ 有界且另有 $m_{\rm ax}(\beta_\chi-s)\gtrsim s^\nu$，$\nu\ge1/2$ 的假设下，(3) 与 (6) 给出
$$
 T^7\log(2+T)\lesssim R^{6-3/\nu}.
$$
这里 (3) 的幅度由[体积不等式 (3)](volume.md)趋零。非纪录点取以前的最大值即得相同的全尺度结论。没有在此证明这两个附加条件。尤其，(1) 和 (2) 说明近线性谱要在多宽的减弱区间存在，仍缺能排除这整个区间的温度或相遇下界。
