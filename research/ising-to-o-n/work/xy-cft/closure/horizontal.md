# 在单调磁弧上消去非磁活动到严格二次以上

**原格研究推导，待复核。** C209 在 [C208](slope.md#结论) 的同一段，取该页的 $s$ 参数、$J,K,K^-,a,z,u,k,n,b$。以下只在 $K^-$ 取导数。取修正表 $Y$ 如[共同半径的真实表 (1)](../extended/flow.md#结论)。记
$$
 \begin{aligned}
      U&=\Pi Y,\qquad W=(1-\Pi)Y,\\
      F(Y)&=\mathcal U(Y)(1+\mathfrak E(Y))m,\qquad
       G(Y)=\mathcal U(Y)(1+\mathfrak E(Y))e ,\\
      d_e(Y)&=\langle e,\mathfrak B_3(Y)e\rangle,\qquad
               d_m(Y)=\langle m,\mathfrak B_3(Y)m\rangle,\\
      c(U)&=\mathcal T(U)(e,e,e).
 \end{aligned}
$$
$\mathfrak E$ 只[去除激发](../extended/excitation.md#结论)，$\mathfrak B_3$ 是未取对称部的伸缩矩阵。取定标左逆如[按轨道细分](../extended/section.md#只选一次更细的分块左逆)。所有表均给有限份严格参数间距。

## 结论

存在固定 $\delta>0$，对中性表定义的全纯函数 $\varphi,\mathscr K$ 及中性向量场 $\mathscr F$，和实际中性表 $\bar U$，使
$$
 \boxed{\begin{aligned}
      v&\asymp M,\qquad M\le C a^{2+\delta},\\
        \bar U&=U+O(a^2),\qquad
            z=\varphi(\bar U)+O(a^{1+\delta}),\\
         \dot{\bar U}&=\mathscr F(\bar U)+O(a^{2+\delta}),\\
            k&=\mathscr K(\bar U)+O(a^{2+\delta}),\qquad
                     \dot M=-k+O(a^{2+\delta}).
 \end{aligned}}                                                       \tag{1}
$$
$\mathscr F=F+\varphi^2 F_2,\ \mathscr K=d_m+\varphi^2 K_2$ 只在中性表上使用。所有系数均与 $K$ 的位置、长度、$a$ 无关。在基点
$$
 \boxed{\qquad
      \varphi(Z_Q)=0,\qquad D\varphi(Z_Q)=\tfrac2c Dd_e(Z_Q)
                                 \quad\text{限在中性部。}\qquad}     \tag{2}
$$
这里的 $\mathscr F$ 只需有限阶 Taylor 及有限次 Lie 导数，不声称在一级损失的复球上有完整解析流。

## 先给带本地高度的上盖

在 [C208 的低速读法](slope.md#使余量能除以速度) 中可以用 [C197 (1)](tilt.md#结论) 和 [C198 (2)](relative.md#结论)。这里不需要依时间拼接后两页的上盖，只在每个位置读磁力和非磁力。由 $f=\widetilde F=0$，
$$
       M=\tfrac12\mathcal T(Z)(m,e,e)z^2+O(z^{2+\delta_0}),
                       \qquad M\le C z^2 a^{\delta_0} .              \tag{3}
$$
第二式用 $|b|\le C a^{1-\epsilon}$、$Z-\Pi Z=O(z)$，$\delta_0$ 可取小。非磁输出投到 $e$ 则得
$$
         X=-d z-\tfrac12 \mathcal T(Z)(e,e,e)z^2+
                                 O(v)+O(z^{2+\delta_0}).
$$
确实 C198 中 $\widehat e_i-z e=O_\xi(z^{2-\xi})$，其中 $|D e|\le C z$，故改变该项只损 $O_\xi(z^{3-\xi})$。C198 的 $o(w)$ 可粗计为 $O(v)$。步中从最近报告时刻移来只付 $O(v)$，由 (3) 可除以 $z$。$Y-Z=O(v)$，故
$$
          d=-c(U)z/2+O(z a^{\delta_0}).                            \tag{4}
$$
必要时减小 $\delta_0$。一切式在缩邻域列成立后可按 C208 固定门槛。下面的误差精度按 (3) 的 $\delta_0$ 和 [C182 的整表余量](gain.md#结论) 于一个预定较强正参数的幂来取。先定二者，再在剩余的较弱空间中预留任何所需的固定有限次间距。这样 $\delta_0$ 无须随下游 Taylor 的阶数减小。C208 的 $\epsilon$ 可在以上小幂固定后取到远小于它们。

在该强参数以后，由 C182、$|Y-Z|\lesssim v$、$\mathfrak E(U)=0$ 及 C183，有
$$
         W=zG(U)+O(z^{1+\delta_1}),\qquad
         \dot Y=F(Y)+uG(Y)+O(v),                                  \tag{5}
$$
某个固定 $\delta_1>0$。第一式若在步中使用，先取最近的报告时刻，单步差为 $O(v)$。第二式是[修正表微分](../extended/flow.md#结论)和[删激发 (2)](../extended/excitation.md#结论)除以 $M$，$V/M=m+u e+P_{\rm hi}V/M$。这里右端的 $O(v)$ 来自原来的 $O(v^2)$。

用 $d_e(Y)=d+O(v)$ 和 (4)–(5) 在 $U$ 处展开，得
$$
          d_e(U)+z\big(Dd_e(U)G(U)+c(U)/2\big)
                           =O(z a^{\delta_2}),\qquad
  \varphi(U)=\frac{-d_e(U)}{Dd_e(U)G(U)+c(U)/2},                     \tag{6}
$$
其中 $\delta_2>0$。由[基点伸缩矩阵的导数 (1)](../extended/base.md#公式) 有 $Dd_e(Z_Q)G(Z_Q)=-c$，故分母在小球非零，得 (2) 和 $z=\varphi(U)+O(z a^{\delta_2})$。

## 中性方程的一次坐标修正

在中性输入处按[归一插入的荷计算](../extended/straight.md#归一插入)，
$$
       \Pi F(U)=F(U),\qquad \Pi G(U)=0,\qquad
                  \Pi DF(U)(1-\Pi)=0 .
$$
这里未归一的 $F$ 已有第三式，因 $\mathfrak E$ 的导数值域在非磁层。取一枚固定有限图线性行 $L$，$L\Pi=0,\ LG(Z_Q)\ne0$，可用 C183 的同一行。置
$$
             y=\frac{L Y}{L G(U)} .
$$
它只在修正表上求导。以下所有 $\delta$ 可逐次减小。由 (5)、
$|u|\le C_\epsilon a^{1-\epsilon}$，取 $\epsilon<\min(\delta_1,\delta_2,1/4)/4$，实时间微分给
$$
 \begin{aligned}
       y&=z+O(z^{1+\delta_1}),\\
       \dot U&=F(U)+y^2 A(U)+u y B_1(U)+O(a^{2+\delta}),\\
       \dot y&=u+y C_1(U)+O(a^{1+\delta}),                         \tag{7}\\
       A&=\tfrac12\Pi D^2F[G,G],\qquad B_1=\Pi DG[G],\qquad
           C_1=\frac{L DF[G]-L DG[F]}{LG}.
 \end{aligned}
$$
第二式在非中性一次误差上使用 $\Pi DF(U)(1-\Pi)=0$，含 $u$ 的一次余量只付 $C a^{2+\delta_1-\epsilon}$。最后一式中，分子 $L\dot Y$ 的零次磁项为零，分母求导只须保留 $D G[F]$。因此不用微分 $W-zG(U)$ 的误差。

置
$$
          \bar U=U-\tfrac12 y^2 B_1(U).
$$
把 $u y B_1$ 用 $\dot y$ 的主项消去，由 $\dot U=F(U)+O(a^{2-\epsilon})$，得
$$
        \dot{\bar U}
            =F(\bar U)+y^2 F_2(\bar U)+O(a^{2+\delta}),
          \qquad
       F_2=A-C_1B_1+\tfrac12(DF[B_1]-DB_1[F]).
$$
由 (6)–(7) 有 $y^2=\varphi(\bar U)^2+O(a^{2+\delta})$，得到 (1) 的表方程。

## 磁矩阵及其余激发

$d_m$ 在中性输入的一次导数消去全部非中性变化。确实[定标方程及伸缩读数](../extended/transverse.md#对定标方程求导)在中性表处逐荷对角，若一次变化来自非中性图，则在相应的两腿位置只能读到异荷块。首层磁式一直中性，固定左逆和实转置保持分块。类似地，$G(U)$ 属于 $O$ 的非中性图块，故 $D\mathfrak B_3(U)[G(U)]$ 在磁与 $S_{\rm hi}$ 间为零。因为后者没有 $O$ 中的荷，按[细分左逆 (1)](../extended/section.md#只选一次更细的分块左逆)逐次在积荷上检验即可。于是
$$
 \begin{aligned}
       k&=d_m(Y)+O(v)\\
        &=d_m(\bar U)+\varphi(\bar U)^2 K_2(\bar U)+O(a^{2+\delta}),
           \qquad K_2=\tfrac12\big(D^2 d_m[G,G]+Dd_m[B_1]\big),\\
          |P_{\rm hi} D m|&\le C z^{1+\delta_1}+C v .
 \end{aligned}
$$
最后一行可先把 $\delta_1$ 限在一以下。第一式和最后一式均用 $D=\mathfrak B_3(Z)+O(v)$。此时
$$
      \dot M=-k-nu-\langle P_{\rm hi} D m,P_{\rm hi} V/M\rangle+O(v).
$$
[C208 (1)–(2)](slope.md#结论) 给 $|n u|\le C_\epsilon a^{3-2\epsilon}$，$|P_{\rm hi}V/M|\le C z$。由 (3)，三项余量均达到 (1) 的精度。

各函数的解析性只需有限次复合。取任何后续有限阶 $N$，可在 (5) 成立的强参数与所问输出参数间按 $N$ 预分足够多个小间距。对 $\mathcal U,\mathfrak E,\mathfrak B_3$ 及各导数分别按间距计费，分母 $LG$ 及 (6) 可在这些有限个球内同时取非零。只影响上盖常数及固定邻域。
