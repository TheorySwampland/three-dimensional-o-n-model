# 把一根远磁腿移入有任意多枚二荷的内盒

**研究推导，待复核。** 三维最近邻零场铁磁单位球面模型，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态先送热力学极限。记 $z=s^1+\mathrm i s^2$，$V(x,y)=\langle z_x\bar z_y\rangle$，$g_d=V(0,d e_1)$，$b_d^2=\langle z_0^2\bar z_{d e_1}^{\,2}\rangle$，$Q_d=[-d,d]^3$，距离用最大范数。以下所用的正表、交换、同号导数都是有限标签的，先在偶周期有限图证明再送体积。

## 两个尺度

内盒半径 $r$，写 $g=g_r$。假设对 $1<\rho<3/2$ 及固定常数有
$$
         b_l\lesssim (r/l)^\rho b_r,\qquad
         g_l\lesssim (r/l)^\rho g,\qquad 1\le l\le r .
$$
本页单独只需 $1<\rho<3$。$f$ 是支于 $Q_{C_0 r}$ 的非负窗，格点高度至多 $C_0/(r^3\sqrt g)$。外腿 $W$ 为非负窗，要求在放大后的内盒满足
$$
 \begin{aligned}
    V(W,y)&\asymp \sqrt g,\\
    H_y(W,x):=\langle z_W z_x \bar z_y^2\rangle
             &\lesssim\sqrt g\, b_r
                \left(\frac{r}{1\vee(r\wedge |x-y|)}\right)^\rho ,
                              \qquad x,y\in Q_{(C_0+2)r}.          \tag{1}
 \end{aligned}
$$
这两个条件可给任意共同倍数的外腿，结论同倍数改变。典型的 $W$ 在 $R\gg r$ 的固定厚壳，高度至多 $C\sqrt g/(R^3 g_R)$，且有上述二点下界及 $X_R:=\sum_{Q_R}V(0,x)\lesssim R^3g_R$。第二行由[远端壳平均 (1)](../twoplane/average.md#结论)得到。确实该处取辅助指数 $\rho'\in(\max(\rho,3/2),3)$，以 $y$ 为原点，$d=1\vee |x-y|$，有
$$
        B(d)=\max_{l\le d}(l/d)^{\rho'}b_l
                        \lesssim b_r\max(1,r/d)^\rho.
$$
对 $W$ 所在壳平均只付 $C (X_R/R^3) B(d)$，故得 (1)。二点上界也由 $X_R$ 的假设得到。外尺度若为宽二荷纪录，$X_R$ 的要求由[普通增长](../twoplane/regular.md#结论)保证。

## 结论

取内盒中 $n\ge1$ 枚有编号的位置 $y_j$，允许相同。写 $S$ 为表的全部编号，令
$$
          d_j=\max\!\left(1,\min\!\left(r,\min_{k\ne j}|y_j-y_k|\right)\right).
$$
一枚时取 $d_1=r$。存在内窗 $u=\sum_{j=1}^n U_j$，每个 $U_j$ 非负，支在 $y_j+Q_{d_j}$，满足
$$
       U_j(x)\le\frac{C(n+1)^{12}}{d_j^3\sqrt g}\frac{d_j}r,\qquad
                             \|U_j\|_1\lesssim \frac{d_j}{r\sqrt g} .           \tag{2}
$$
记 $\bar z_A=\prod_{j\in A}\bar z_{y_j}$，这里表 $A$ 也可再添独立的非负窗标签。分母 $Z_S=\langle z_u^n\bar z_S\rangle$ 为正。有
$$
 \boxed{\begin{aligned}
     \frac{\langle z_W z_u^{n-1}\bar z_S\rangle}{Z_S}
          &\le C(n+1)^C,\\
     \frac{\langle z_W z_u^n\bar z_S \bar z_f\rangle}{Z_S}
          &\le C(n+1)^C,\\
     \frac{\langle z_W z_u^n\bar z_S \bar z_{y_j}\rangle}{Z_S}
          &\le C(n+1)^C\,\frac{b_r}{\sqrt g}
                                    \left(\frac r{d_j}\right)^{\rho-1} .
 \end{aligned}}                                                      \tag{3}
$$
最后一行只付指定 $j$ 的最近距离，不付其余点的最近距离。所有常数只依赖模型、固定几何、$\rho$ 与假设的常数，特别不依赖 $n$。所以多项式可换成 $C_1^n$。$f,W$ 的高度整体放大时，相关式只按一次齐性增加。若由另一内尺度改取 $r$ 为其固定 $4^K$ 倍，在新的 $r$ 上使用同一假设常数即可，式 (2)、(3) 的幂次常数不含 $K$。

## 内窗的选择

取固定充分小的 $\delta>0$。置
$$
   l_j=\lfloor\delta d_j/(n+1)^4\rfloor,\qquad
   a_l=|Q_l|^{-1}\sum_{Q_l}V(0,x),\qquad
   U_j=\frac{\sqrt g}{a_{l_j}|Q_{l_j}|}\mathbf1_{y_j+Q_{l_j}} .
$$
$l=0$ 时 $a_0=2/N$。由[盒内平均与轴值](../../large-charge/tensorhardy.md#轴值和与盒内和)及[逐点尺度比较](../../continuity/prediction.md#逐点的尺度比较)，有 $a_l\gtrsim r g/(1+l)$ 于 $0\le l\le r$，得到 (2)。每个 $j$ 都有 $V(U_j,y_j)=\sqrt g$。当 $l_j\ge1$ 时，$y_k\ne y_j$ 对全部 $k\ne j$ 成立，并有
$$
      V(U_j,y_k)\lesssim\sqrt g\,\frac{l_j}{d_j}
                         \le C\delta(n+1)^{-4}\sqrt g,\qquad k\ne j . \tag{4}
$$
这是因 $V(x,y_k)\le g_{\lfloor d_j/2\rfloor}\lesssim(l_j/d_j)a_{l_j}$。没有对 $l_j=0$ 的点要求 (4)。

记 $H_y(W,u)$ 为 (1) 按内窗加权。则
$$
       V(u,f)\lesssim n,\qquad
       H_{y_j}(W,u)\lesssim (n+1)^{1+4\rho} b_r(r/d_j)^{\rho-1}.          \tag{5}
$$
第一式用 $\sup_x V(x,f)\lesssim\sqrt g$，直接对 $g_l$ 分壳。第二式中若 $k\ne j$ 且两点不同，$U_k$ 的支撑离 $y_j$ 至少 $|y_k-y_j|/2$。故 (1)、(2) 给出一份 $C b_r(r/d_j)^{\rho-1}$，因为 $d_k\le r\wedge |y_k-y_j|$，一次质量中的 $d_k/r$ 消去一幂。两点相同时 $d_j=d_k=1$ 仍有此界。对 $U_j$ 自身，在半径 $l_j$ 的盒中作均匀平均，用 $\rho<3$ 得 $C b_r(d_j/r)(r/(1+l_j))^\rho$，再由 $1+l_j\gtrsim d_j/(n+1)^4$ 得 (5)。

## 无需全表分母下界

对任意子表 $A\subset S$，令 $m=|A|$，
$$
     \chi(A)=\frac{\langle z_u^m\bar z_A\rangle}{m!},\qquad
     \chi_W(A)=\frac{\langle z_W z_u^{m-1}\bar z_A\rangle}{(m-1)!}
                                                     \quad(m\ge1).
$$
保持原来选定的 $u$ 不变。对任何非空 $A$，
$$
             \max_{j\in A}\chi(A-j)
                    \lesssim \frac m{\sqrt g}\,\chi(A).              \tag{6}
$$
取左边的一个最大点 $j$。先设 $l_j\ge1$。给两张表 $z_{U_j}\bar z_{y_j}$ 与 $z_u^{m-1}\bar z_{A-j}$，指定第一表的负腿作[常数一的根式交换 (1)](../reconnect/exchange.md#结论)。一种输出是两表合在一起，另一种是将负标签 $j$ 同第二表的某枚负腿 $k$ 互换。除去共同阶乘就有
$$
   \sqrt{\sqrt g\,\chi(A-j)}
        \le \sqrt{\partial_{U_j}\chi(A)}
              +\sum_{k\in A-j}\sqrt{ V(U_j,y_k)\,\chi(A-k)} .
$$
这里 $\partial_{U_j}$ 是在正窗 $u$ 上取方向导数。由 (4) 和最大点的选择，固定 $\delta$ 充分小可使整份和至多为左边一半。故 $\partial_{U_j}\chi(A)\gtrsim\sqrt g\,\chi(A-j)$。

若 $l_j=0$，用对任何平面荷表 $D$ 的比较
$$
                  \langle |z_y|^2 D\rangle\ge(2/N)\langle D\rangle .
$$
确实在球面配对中插入两枚第一实色所给的矩，至少是插入两枚第三实色的矩。后者只能相互配对，前者可这样做，也可分别接向旧平面腿，内积非负。两个平面轴由旋转给相同值，所有平面外的轴也彼此相同，使用单位约束即可。于是该处的 $U_j=\sqrt g\,\delta_{y_j}/a_0$ 仍给 $\partial_{U_j}\chi(A)\ge\sqrt g\,\chi(A-j)$。最后用 $0\le U_j\le u$ 及多项式的非负系数，$\partial_{U_j}\chi(A)\le m\chi(A)$。这就得到 (6)，从 $\chi(\varnothing)=1$ 还可逐级读出正性。

## 一根额外腿

将一张非空表中 $z_W$ 与空表作同一根式交换，得到
$$
        \sqrt{\chi_W(A)}
               \le \sum_{j\in A}\sqrt{V(W,y_j)\chi(A-j)} .
$$
由 (1)、(6)，$\chi_W(A)\lesssim m^3\chi(A)$，这给 (3) 第一式。

为证明其余两式，允许在 $A$ 中再添一个非负反端窗。固定正源 $u$，负源的配分 $\langle e^{z_u+\bar z_p}\rangle$ 及其先对正源作 $W$ 方向导数的版本，在 $p$ 上均有非负系数的实稳定逼近，见[共用终窗的实根式](../cascade/remaining.md#剩余磁窗仍有负根乘积)，交换两种荷即可。两式在 $p=0$ 的标号导数正是 $\chi(A),\chi_W(A)$，由总荷配平得阶乘。故给定同号背景后再加负标签的比，随其它负标签的加入不增。具体可在每个非负逼近上对两个待加方向用 Rayleigh 不等式，先保留已有标签的偏导，再令 $p=0$。

于是 $\chi(A+f)\le V(u,f)\chi(A)$。对 $\chi_W(S+f)$ 的根式交换，单独抽到 $f$ 时给根号内的 $V(W,f)\chi(S)$，抽到 $j\in S$ 时至多给根号内的 $V(W,y_j)V(u,f)\chi(S-j)$。结合 (5)、(6) 及 $V(W,f)\lesssim1$ 得
$$
                        \chi_W(S+f)\lesssim(n+1)^4\chi(S).
$$
这就是 (3) 第二式。

最后再添 $y_j$，在 $\chi_W$ 的同号比较中只保留原有的那一枚 $y_j$，得到
$$
     \frac{\chi_W(S+y_j)}{\chi(S)}
        \le\frac{\chi_W(S)}{\chi(S)}
              \frac{\chi_W(y_j,y_j)}{\chi_W(y_j)}
        \le C n^3\,\frac{H_{y_j}(W,u)}{V(W,y_j)}.
$$
由 (5) 及 (1) 给出 (3) 第三式。这个步骤没有把 $y_j$ 的两次出现分开成两枚普通弱响应。
