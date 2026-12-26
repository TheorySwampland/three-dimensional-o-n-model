# 双窗与一访的反向估计及局部场的横向损失

**研究推导，待复核。** 沿用[任意两枚弱端](low.md)的三维 $\beta_\chi$、W、完整小窗 $Q$、$n=s^3$、$g_s=a_s^2$、$b_s$、$\Gamma_s=s^3 b_s$、$h_i=C(2i-x-y)$ 及 $M(u,v)=C(u+v-x-y)$。$x,y$ 是任意两枚弱端。普通桥 $\nu_{xy}$ 的全程平方余振幅为 $q$，$Z=\Gamma_s^{-1}\sum_{i\in Q}T_i$，$H=\int Z\,d\nu_{xy}$。$G$ 为初图复二点，$G^q$ 含余振幅。令
$$
     \Delta(u,v)=\int[G(u,v)-G^q(u,v)]\,d\nu_{xy}.
$$
允许弱外图以及[增广图](pair.md)中的两种场。初图均按零场图读，增广图的场点也参与普通配对。

## 结论

给定固定 $B\ge1$，$f,g$ 为 $Q$ 上的两张概率表，要求 $f_u,g_v\le B/n$。记 $\Delta(f,g), M(f,g)$ 为双线性平均。则
$$
  \boxed{\quad
     g_s H\asymp_B\Delta(f,g)\asymp_B M(f,g).
   \quad}                                                           \tag{1}
$$
特别可对任意两座固定体积比例的内窗取平均，不要求它们相邻或互不相交。更具体地，有固定 $c>0$ 使得
$$
   \nu_{xy}\{Z\ge c,\ G(f,g)-G^q(f,g)\ge c g_s\}\ge cH .             \tag{2}
$$

如在这张图上加一枚新的同向场 $w=t f/a_s$，取 $0<t\le T$，$T<\infty$ 固定。写 $K_w(x,y)=\langle Y_xY_y\rangle_w$，$C_w(x+y)=\langle z_x z_y\rangle_w$。有
$$
  \boxed{\quad
     G(x,y)-2K_w(x,y)
          \asymp_{B,T} C_w(x+y)\asymp_{B,T} t^2 H .
   \quad}                                                           \tag{3}
$$
对已经增广的零场图，此处的新场指独立加到普通图上的外场，初始共同自由点仍可转动。所有比较均为对原图读数的相对比较，不需要 $G(x,y)$ 有原格下界。

## 选择两处测试位置

首先由[删路后的两点 (3)](anchor.md#弱端只出现一次)和[双窗合并](pair.md#两枚端点可在窗内或取场点)，
$$
                 0\le\Delta(f,g)\le M(f,g)/2\lesssim_B g_s H .
$$
当 $H>0$ 时只须证 (2)。取 $E=\{u:f_u\ge1/(2n)\}$ 和 $F=\{v:g_v\ge1/(2n)\}$。两者各含至少 $n/(2B)$ 个点。以下先取 $s$ 充分大。以边长 $r=\lfloor\lambda s\rfloor$ 的立方格块 $U\subseteq Q$ 有界重叠地覆盖 $Q$，$\lambda>0$ 为稍后取的小常数。只留 $E_U=E\cap U$ 至少占 $c_B$ 比例的格块。选定 $c_B$ 充分小，则保留的 $E_U$ 合计仍至少 $n/(4B)$ 个点，重叠计数允许。由[一访的单点下界](root.md#结论)，
$$
       \Gamma_s^{-1}\sum_U\sum_{i\in E_U}h_i\gtrsim_B H.            \tag{4}
$$

令
$$
         L_U(q)=\operatorname{Av}_{u\in E_U,\,v\in F}G^q(u,v).
$$
原格完整内区有 $L_U(1)\ge c_0 g_s$。称路属事件 $\mathcal D$，若某一座保留格块有 $L_U(q)< c_0 g_s/2$。由于 $G-G^q$ 逐点非负，又 $f,g$ 在对应集合中各至少为 $1/(2n)$，
$$
            G(f,g)-G^q(f,g)\gtrsim_B\lambda^3 g_s
                          \qquad(\mathcal D).                      \tag{5}
$$

## 绝对时间迫使原响应下降

在[弱端低阶矩 (3)–(7)](low.md#辅助端只需平均控制)中，用 $F$ 代替测试格块 $V$，用 $E_U$ 代替 $u$ 的平均域。具体令
$$
    A=G(y,Q),\quad
    F_i'=\operatorname{Av}_{v\in F} C(2i-y-v),\qquad
    B_{iu}'=\operatorname{Av}_{v\in F} C(i+u-y-v) .
$$
有 $G(i,y)\gtrsim A>0$，$\sum_{i\in Q}F_i'\lesssim_B n b_s A$。给定 $K\ge1$，把任一保留格块中的
$$
          F_i'+d_r\operatorname{Av}_{u\in E_U}B_{iu}'>K b_s A
$$
标为坏点，$d_r=b_r/g_r$。由 $|E_U|\gtrsim_B |U|$，可将平均放大到全 $U$，按所引双窗合并估计及有界重叠，坏点至多 $C_B n/K$ 个。故[稀疏集上的一访](root.md#结论)给出
$$
   \Gamma_s^{-1}\sum_{\text{坏点}} h_i\lesssim_B K^{-\zeta}H ,
              \qquad 0<\zeta<1-2D_2/3 .
$$
对 $i\in E_U$ 中的好点，
$$
     \int T_i L_U(q)\,d\nu_{xy}
        \lesssim_B K b_s
             \left(\operatorname{Av}_{u\in U}M(i,u)+h_i/d_r\right).
$$
这是[从 $v$ 读一次开迹](anchor.md#弱端只出现一次)，标签重合也可用。由小格块的双窗合并，$\sum_{i\in U}\operatorname{Av}_{u\in U}M(i,u)\lesssim d_r^{-1}\sum_{i\in U}h_i$。于是对 $i,U$ 求和，除以 $c_0g_s/2$ 并加回坏点，有
$$
     \Gamma_s^{-1}\sum_U\sum_{i\in E_U}
                 \int_{\mathcal D^c} T_i\,d\nu_{xy}
                  \lesssim_B [K^{-\zeta}+K\lambda^\alpha] H,
                         \quad 0<\alpha<D_2-2\Delta .
$$
先固定充分大的 $K$，再固定充分小的 $\lambda$。由 (4) 及 $\int T_i=h_i/2$，再用重叠数有界，有 $\int_{\mathcal D} Z\,d\nu_{xy}\gtrsim_B H$。由[时间低阶尾界](low.md#任意两枚弱端的普通桥有低于一次的相对时间矩)去掉 $Z$ 很小的部分，再按 $\int Z^2\lesssim H$ 用 Cauchy，结合 (5) 得 (2)。

有界 $s$ 时取 $u,v$ 分别使 $f_u,g_v\ge1/n$。普通桥访 $u$ 的质量为 $h_u\gtrsim b_s H$，访及时有一致正概率使 $T_u$ 超过固定正数，见[末段时间与访问点数](anchor.md#小格内平均)。此时 $G^q(u,v)\le\sqrt{1-T_u}\,G(u,v)$，给出相应的固定下界。故 (2) 对全部尺度成立，(1) 随即得到。

## 一枚新增的纵场

令 $D(w)=\langle e^{X_w}\rangle$，$D_q(w)$ 表读完桥后同一读数，场腿也乘剩余振幅。由[实际横路](../arm/vacuum.md#记号与抽路)，
$$
      G(x,y)-2K_w(x,y)=\int\frac{D(w)-D_q(w)}{D(w)}\,d\nu_{xy}.
$$
复 Wick 及 $G(f,f)\lesssim_B g_s$ 给 $D(w)\lesssim_{B,T}1$。指数逐项展开后，所有中性表的损失均非负，保留二次项得到
$$
      D(w)-D_q(w)\ge\frac{t^2}{4g_s}[G(f,f)-G^q(f,f)] .
$$
用 (1) 得到所需下界。另一方面，Ginibre 及[同号实腿的上界](../../large-charge/uniformtilt.md#有限图估计)给出
$$
    G(x,y)-2K_w(x,y)
       \le \langle z_x\bar z_y\rangle_w-2K_w(x,y)
       = C_w(x+y)\le \frac{t^2}{8g_s} M(f,f).
$$
最后一个系数也可按实际配偶直接读出。两枚正腿都须接到新场标签，抽出两路后去掉未用场只增大其权，剩下恰是分子在 $t=0$ 的首项。再次用 (1) 即得 (3)。

因此在固定剂量范围内，真正的横向核损失和同号响应均可由一访控制，也能反过来控制一访。此处没有让 $T$ 随格距增长。
