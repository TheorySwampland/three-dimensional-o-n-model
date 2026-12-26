# 精确径向速度给出的质量方程与两个单位的虚移

**研究推导，待复核。** 在[外楔交半径的解析向量](causal.md)的三维 XY、$\beta_\chi$ 和 W 下，应用[正半径上的闭形式](../modular/pencil.md)及[光面抛物线的精确能量二次式 (5)](../action/speed.md#抛物线)。得到质量嵌入向量 $u(z)$ 在 $z$ 与 $z+2i$ 之间的弱等式。实边上不把无界质量算子直接作用于纯指数。

## 结论

沿用[一次的对数坐标 (2)](causal.md#标量的一次坐标)，$\alpha=2\Delta-1$，$\nu=1-\alpha/2$，$d(v)=v^2+\nu^2$。在 $\widehat R>0$ 部分的重数空间 $\mathcal V$ 上，用[闭形式](../modular/pencil.md)的记号，内积对第二变量线性。取
$$
             A_v(a,b)=v^2\langle a,b\rangle+v B(a,b)+C(a,b).
                                                                    \tag{1}
$$
$C$ 为非负闭形式，$B$ 为 Hermitian 形式，在其形式域 $\mathcal D$ 有 $|B[a]|\le 2\|a\|\sqrt{C[a]}$。于是 (1) 对实 $v$ 非负。这里 $A_v$ 是 $\widehat R\mathsf M^2\widehat R$ 在对数半径 Fourier 端的形式，精确定义见下节。

对 $\Im z>0$，$u(z)$ 在 $\mathcal D$ 内，且为该形式范数下的全纯向量。对于实边上 $u$ 的任一范数 Lebesgue 点，从上侧竖直取极限也在 $\mathcal D$ 中收敛。对这些全部参数有
$$
 \boxed{\qquad
      A_{z+i}(a,u(z))=d(z+i)\langle a,u(z+2i)\rangle
                \qquad(a\in\mathcal D).
       \qquad}                                                     \tag{2}
$$
左侧只对 $v$ 的二次多项式取复值。并且
$$
      \boxed{\quad
          A_v(a,a)\ge d(v)|\langle u(v+i),a\rangle|^2
                            \qquad(v\in\mathbb R,\ a\in\mathcal D).
             \quad}                                                \tag{3}
$$
这里没有假定 $B,C$ 的算子域共同包含 $u(z)$。(2) 只给固定线性组合的弱等式。若 $u$ 恒为零，上式仍成立，以下并未证明一次空间在外楔交零半径上的分量消失。

## 紧支测试与局域性

以 $x=\log\widehat R$，正半径部分表示为 $L^2(dx;\mathcal V)$，$\mathsf M$ 为物理质量，记
$$
              \mathcal E(h,k)=\langle\mathsf M h,\mathsf M k\rangle .
$$
用[闭形式](../modular/pencil.md)的下列两项。对紧支向量 $\psi(x)$，$e^x\psi\in\operatorname{Dom}\mathsf M$ 当且仅当其 Fourier 变换几乎处处在 $\mathcal D$，且 $\int A_v[\widehat\psi(v)]\,dv<\infty$。此时右侧为 $\mathcal E[e^x\psi]$。具体地，对 $a,b\in\mathcal D$ 及标量 $f,g\in C_c^\infty(\mathbb R)$，
$$
        \mathcal E(e^x f a,e^x g b)
                =\int\overline{\widehat f(v)}\,\widehat g(v)A_v(a,b)\,dv .
                                                                    \tag{4}
$$
紧支的对数坐标测试在零半径上延为零。另由[质量的传播 (1)](../action/radial.md#结论)，若两个 $\operatorname{Dom}\mathsf M$ 向量在 $\widehat R$ 上的谱支撑有严格正距离，则其 $\mathcal E$ 配对为零。确实 $\cos(t\mathsf M)$ 的配对在零附近恒零，取负二阶导数即可。此处对 $\widehat R$ 的传播由[外楔交的光面平移](../action/cost.md#一个二次代价)和同一传播证明得到。光滑紧支于 $\widehat R>0$ 的谱截断保持形式域，见[径向 Lipschitz 相位 (5)](../action/radial.md#乘以径向相位)，对径向标量函数作 Fourier 积分即可。

## 用实际起始向量取得弱等式

固定 $\Im z>0$，取[因果嵌入 (5)](causal.md#有方向的嵌入)中的 $h_z(x)=\chi(x)e^{izx}$，$\chi$ 为光滑函数，$x>x_0$ 恒一，$x<x_0-1$ 恒零。它在一次物理质量平方 $\mathsf M_1^2$ 的**算子域**内。确实在右端再截至 $x\le n$，过渡宽一，按[一次微分 (2)](causal.md#标量的一次坐标)在该图范数收敛，因为右端各导数都指数下降。于是 $J h_z\in\operatorname{Dom}\mathsf M^2$。在 $x>x_0$ 上有
$$
   \begin{aligned}
        (P_+J h_z)(x)&=e^{izx}u(z),\\
        (P_+\mathsf M^2J h_z)(x)
          &=(P_+J\mathsf M_1^2 h_z)(x)
                     =d(z+i)e^{i(z+2i)x}u(z+2i).
   \end{aligned}                                                   \tag{5}
$$
第二式因为 $\mathsf M_1^2 h_z$ 在 $x>x_0$ 恰为 $d(z+i)e^{i(z+2i)x}$，其余较小半径上的改变不影响这里。没有对 $\mathsf M^2$ 和 $P_+$ 交换次序。

在 $x>x_0$ 上用任一非零光滑紧支截断乘第一行。由上一节，截后向量在 $\operatorname{Dom}\mathsf M$ 内。除去 $e^x$ 后，其 Fourier 变换是非零标量函数乘 $u(z)$，故闭形式的紧支域性质给 $u(z)\in\mathcal D$。

取支在该半轴上的标量测试 $f$ 与 $a\in\mathcal D$，计算
$$
                         \mathcal E(e^x f a,Jh_z).
$$
由算子域和 (5)，读数是
$$
                d(z+i)\langle a,u(z+2i)\rangle
                         \int\overline{f(x)}e^{i(z+i)x}\,dx .
$$
另一方面，第二槽先用支在 $x>x_0$、在 $f$ 支撑邻域恒一的紧支截断，局域性保证配对不改。使用 (4)，第二槽除去 $e^x$ 后，在所需邻域为 $e^{i(z+i)x}u(z)$。Fourier 乘子 $v$ 只对应该标量因子的 $-i\partial_x$，故读数也等于
$$
                        A_{z+i}(a,u(z))
                             \int\overline{f(x)}e^{i(z+i)x}\,dx .
$$
取积分非零的 $f$ 就给出开上半平面的 (2)。

## 实边值和图范数

对上半平面中的 $z,w$，置 $l=\bar z-i,\ r=w+i$。由 (2)、Hermitian 性及二次项直接得到多项式
$$
 \begin{aligned}
   A_v(u(z),u(w))
      &=(v-l)(v-r)\langle u(z),u(w)\rangle\\
      &\quad+\frac{v-r}{l-r}
                    d(l)\langle u(z+2i),u(w)\rangle\\
      &\quad+\frac{v-l}{r-l}
                    d(r)\langle u(z),u(w+2i)\rangle .
 \end{aligned}                                                     \tag{6}
$$
确实已指定最高项及在 $l,r$ 两点的值。这里 $|r-l|\ge2$，没有靠近实轴时的分母损失。令 $v=0$ 得 $C(u(z),u(w))$ 的连续公式。特别对所有 $z$，
$$
                     C[u(z)]\le C_0(1+|z|)^3 .
$$
在对角上还可由 (2) 直接使用 $|B[u(z)]|\le2\sqrt{C[u(z)]}$ 把右端改成 $C_0(1+|z|)^2$。在开半平面上由 (6) 得 $u$ 按 $\mathcal D$ 范数连续。取三角形上的 $\mathcal D$ 值积分，映入 $\mathcal V$ 后由全纯性为零，故本身为零，得形式范数全纯。

在每个范数 Lebesgue 边值点，$u(\tau+i\epsilon)$ 按 $\mathcal V$ 范数收敛。对任两列趋近该点的竖直参数，(6) 右侧所有项分别有同一极限。由 (6) 的 $v=0$ 值及极化，得两列之差的 $C$ 形式趋零。闭性使 $u(\tau)$ 属于 $\mathcal D$ 并有形式范数收敛。$B$ 对此范数连续，因而 (2)–(6) 中相关的参数也可取上述实边值。这一步无需假设过轴紧集上有 $\mathsf M^2$ 的一致算子图范数。

## 一次投影下界

对 $a\in\mathcal D$，$f\in C_c^\infty(\mathbb R)$，写 $\psi=e^x f a$，令 $h=J^*\psi$。$J$ 交织质量的谱，故
$$
           \|\mathsf M_1 h\|^2\le\mathcal E[\psi].
$$
由[对右半轴的伴随公式](causal.md#有方向的嵌入)，$h$ 支在 $f$ 支撑下端以右，且
$$
          \widehat{e^{-x} h}(v)=\langle u(v+i),a\rangle\widehat f(v).
$$
右边乘 $v^j$ 对任意固定 $j$ 仍平方可积。一次质量的能量恰为
$$
             \int (v^2+\nu^2)|\widehat{e^{-x}h}(v)|^2\,dv .
$$
为核对域，$e^{-x}h$ 有一阶平方可积导数，$h$ 平方可积且支撑下端有限。先在大正 $x$ 截断，再作紧支平滑，可同时在 $L^2(dx)$ 及 $e^{-x}$ 加权后的一阶 Sobolev 范数内逼近。对逼近列直接用 (2) 所据的一次微分式，闭性给所需等号。代入 (4)，得到对所有 $f$ 的积分比较。以 $\widehat f$ 的模平方在任一实 $v$ 处集中，且两侧权连续、至多二次增长，即得 (3)。

(2) 还未迫使 $u$ 为常值或等距。对实 $\tau$，在 (6) 中取 $z=w=\tau$ 可把一次项写成
$$
      B[u(\tau)]=
           \Im\!\left[d(\tau+i)\langle u(\tau),u(\tau+2i)\rangle\right]
                                      -2\tau\|u(\tau)\|^2 .
$$
因此保留一次项时，连续复参数取值及其在实边上的控制都只涉及有界向量，原始无界作用已经由紧支测试完成。
