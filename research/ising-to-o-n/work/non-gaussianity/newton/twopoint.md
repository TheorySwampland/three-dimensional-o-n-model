# 两个不同的近端用初图磁核加权

**研究推导，待复核。** 三维零场最近邻铁磁单位球面，固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md)的周期热力学极限。先固定尺度，再取体积上下极限。写 $z=s^1+\mathrm i s^2$，
$$
 G(i,j)=\langle z_i\bar z_j\rangle,\quad g_h=G(0,he_1),\quad
 b_h^2=\langle z_0^2\bar z_{he_1}^{\,2}\rangle,\quad
 X_R=\sum_{i\in Q_R}G(0,i).
$$
给定平面平方振幅 $a_i=|z_i|^2$，写
$$
      G_a(i,j)=\langle z_i\bar z_j\rangle_a,\qquad
   m_i=G_a(i,F),\qquad C_{ij}=\langle z_i z_j\bar z_F^{\,2}\rangle_a ,
$$
其中 $F$ 是非负磁窗，角矩含每枚标签的实际长度。$\mathbb E$ 是对真实 $a$ 的平均。本页不假设 W。不使用 $a$ 的格条件。

## 一枚可截断的响应

固定 $3/2<\rho<3$，令 $B_r=\max_{1\le l\le r}(l/r)^\rho b_l$。取充分大的二进 $h$ 满足 $B_h\le C_0 b_h$。令 $D=Q_h$，$D'=Q_{\lceil Lh\rceil}$，其中 $L$ 为充分大固定常数。写
$$
     d=|D|^{-1}\sum_{j\in D}G(j,F).
$$
有常数 $\tau>0$ 使
$$
 \boxed{\quad
 \liminf_{\rm vol}\frac1{|D'||D|}
 \sum_{\substack{y\in D',\,z'\in D\\ |y-z'|_\infty\ge\tau h}}
          \mathbb E\big[G_a(y,z')\,\min(m_y,d)\,m_{z'}\big]
                          \gtrsim d^2 b_h .
       \quad}                                                       \tag{1}
$$
外窗 $F$ 不必与内盒相隔，$d$ 可任意小。以下把第二个近端也记作 $z'$，避免与自旋混淆。

在角图读一条 $F\to y$ 的未归一普通桥，积分含初始 $a$ 并对 $y\in D'$ 求和，记作 $\nu$。以 $T_{z'}$ 记在 $z'$ 的总停留，$T_D=\sum_{z'\in D}T_{z'}$，令
$$
           T^\circ=\sum_{z'\in D}T_{z'}\,
                           \mathbf1_{\{|y-z'|_\infty\ge\tau h\}},
                  \qquad M_h=h^3 b_h .
$$
取 $\tau$ 足够小。有
$$
        \liminf_{\rm vol}\int T^\circ d\nu
             \gtrsim |D| d M_h,\qquad
        \limsup_{\rm vol}\int T_D^2 d\nu
             \lesssim |D|d M_h^2.                                  \tag{2}
$$
确实，平均回[真实普通桥](../traceaxis/color.md#一份公共的底层测度)后，第二式为[一根弱腿的时间矩 (4)](../twoplane/weak.md#第二端放到固定倍数的大胞)，尺度只差固定倍率。第一式取该处 (5) 证明中的壳窗版本。对每个 $z'\in D$，取 $f$ 为以 $z'$ 为心、半径从 $\tau h$ 到 $C h$ 的厚壳指示，选常数使其包含[二荷纪录的壳 (2)](../twoplane/regular.md#结论)且支于 $D'$。写 $H_{u v}(z')=\langle z_{z'}^2\bar z_u\bar z_v\rangle$，则
$$
    2H_{F f}(z')G(z',f)\ \ge\ G(z',F)H_{f f}(z'),\qquad
    H_{f f}(z')\gtrsim h^6 g_h b_h,\qquad G(z',f)\lesssim h^3 g_h .
$$
按[一访恒等式 (5)](../traceaxis/active.md#普通链的绝对时间)求和即得 (2)。

给定 $a$ 后，终点 $y$ 的桥质量恰为 $m_y$，故 $\nu\{m_y<\epsilon d\}\le\epsilon d |D'|$。由 (2) 和 Cauchy，取固定 $\epsilon\in(0,1)$ 足够小，$\{m_y\ge\epsilon d\}$ 仍承载 (2) 第一式所给下界的一半。另一方面在每张角图上
$$
         \int T_{z'}\,d\mu^a_{F y}
           =\tfrac12\langle z_{z'}^2\bar z_y\bar z_F\rangle_a
                   \le G_a(y,z')\,m_{z'} .
$$
上界可先在普通配对展开中读完一条桥，另一条桥的余表质量由角图单调性上控。乘回 $\min(m_y,d)$ 后在上述事件上积分，得到 (1)。

## 两根外腿在共同表

在任意有限图给定 $a$ 后，有
$$
              \big(G_a(i,j) C_{ij}\big)_{ij}\succeq0 .              \tag{3}
$$
这是[一访核的逐项积](../reconnect/product.md#有限图上的结论)在单张角图上的延拓。为说明两根窗腿可取不同真点，先固定 $u,v$ 取代这两根。按该文的双角展开，两份角度取 $\phi-\psi,\phi+\psi$，两份耦合相同。边作用积展开为非负组合 $R(\phi)R(\psi)$，其中 $R$ 是实的余弦乘积。在 $i,j$ 上以实系数 $t_it_j$ 求和，角标签给出
$$
      \sqrt{a_u a_v}\,Z(\phi)\overline{Z(\psi)},\qquad
              Z(\phi)=\sum_i t_i a_i e^{\mathrm i(2\phi_i-\phi_u-\phi_v)}.
$$
每项角积分均非负，按 $F_uF_v$ 求和即可。半径为零或腿有重合均不影响此式。

现在取 $A^2=X_R/R^3$，$F=\mathbf1_{Q_R}/(R^3 A)$，$L h\le R/4$，于是 $d\asymp A$。由 (3) 及 $a_i\le1$，对 $i,j\in D'$ 有
$$
        \limsup_{\rm vol}\mathbb E\,G_a(i,j) C_{ij}
               \le \sqrt{\langle z_i^2\bar z_F^2\rangle
                            \langle z_j^2\bar z_F^2\rangle}
                    \lesssim B_R .                                  \tag{4}
$$
这里用了[磁窗一访 (2)](../twoplane/average.md#结论)。因此在
$$
                           B_R=o(A^2 b_h)                           \tag{5}
$$
时，(1) 中的 $\min(m_y,d)m_{z'}$ 可以减去 $C_{y z'}$ 而保留下界。从角图的 $F\to y$ 桥来看，这一减项控制着末表的 $z'\to F$ 响应。事实上共同扣量给出两种指定配对中的一种，因两枚 $F$ 完全相同而恰为 $C_{y z'}/2$。在此读法中 $G_a(y,z')$ 始终在初始表上。

例如同时有 $A^2=R^{-1+o(1)}$、$B_R\le R^{-\beta+o(1)}$、$h=R^{\lambda+o(1)}$ 和 $b_h=h^{-\beta+o(1)}$，其中 $\beta>1$，则 $0<\lambda<(\beta-1)/\beta$ 足够。在这里近端下界的单位是 $A^2 b_h$。若能提高到 $A^2 g_h$ 且 $g_h=h^{-1+o(1)}$，同样比较便能用到 $\lambda<\beta-1$。未从 (1) 得到这一加强，也未假设两个尺度的二荷衰减幂总能同时实现。
