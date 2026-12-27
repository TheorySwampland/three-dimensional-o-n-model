# 实根的单腿响应在两个正势之间

**研究推导，待复核。** 在[凸化报告管](hull.md#凸管)的三维最近邻零场球面、取态、W、宽二荷纪录及共同极限下，本页从连续盒的正锥约束提取一个点态结论。不需要先证明极限核的逆是 M 阵。

## 结论

令 $D$ 是[初始极限](divisor.md#初始极限)中的闭立方盒，$G$ 为单色磁核。记 $R$ 为连续实向量场上的实有界线性泛函，满足
$$
                     R(h)\ge0\qquad (h\in\mathscr H).
$$
它是有限向量测度。可取任意可见根的[归一梯度](residue.md#多重根的梯度)，也可取 $R(h)=C_{2l}(f;h)$，$f\in\overline{\mathscr H}$，$l\ge3$，由[分别凸化](hull.md#分别凸化两种方向)；可见根的四阶响应和也适用。取任一常值闭未来向量 $w$，令 $\mu$ 是标量正测度 $\langle R,w\rangle$。在开盒 $D^\circ$ 内，$\mu=r(x)\,dx$，有
$$
  \boxed{\begin{gathered}
       \mu(E)\le C\,\mu(D^\circ)|E|^{1-\rho/3}
                    \quad (E\subset D^\circ\text{ 可测}),\\
       \exists\ \nu\ge0,\qquad
       \nu(D)\le C\mu(D^\circ),\qquad
                  r\le G\nu\le2r\quad\text{几乎处处}.
  \end{gathered}}                                                     \tag{1}
$$
$\nu$ 为支在闭盒的有限测度，$G\nu(x)=\int_D G(x,y)\,d\nu(y)$。因此除非 $\mu(D^\circ)=0$，内区密度在几乎处处均有 $c\mu(D^\circ)$ 的正下界。这里没有判定 $\mu$ 的盒界部分，也未把 $r$ 本身直接写成正势。

## 常角、变精度

设 $v$ 为非负、内支、足够光滑的空间权，令
$$
        B_v=G v(I+G v)^{-1}=I-(I+Gv)^{-1}.
$$
先在连续函数上定义，作用于测度时按
$B_v=G\sqrt v (I+\sqrt v G\sqrt v)^{-1}\sqrt v$
的转置配对理解，最后一式中的矩阵乘法次序在作用于列测度时保持不变。更明确地，$u=B_v\mu$ 是
$$
                    u+G(vu)=G(v\mu)                               \tag{2}
$$
的唯一一次可积解，以下也说明其存在性。

对此 $v$ 用单一横色 $j$、常数角 $q$ 的一份[报告](divisor.md#每份报告的管)，$s=\sinh q,\ c=\cosh q$。报告核为 $I+\sqrt v G\sqrt v\succeq I$。由 $R$ 的假设，$P_{\mathcal Q}^\top R$ 在原闭未来锥上非负。它的时间色与 $j$ 色两行是
$$
 \begin{pmatrix}
      R_0+s^2 B_v R_0-sc B_v R_j\\
      R_j+sc B_v R_0-c^2 B_v R_j
 \end{pmatrix}.
$$
第一行加或减第二行都是非负测度。令 $q\to+\infty$，用两行之差及两行之和除以 $e^{2q}$，分别得到
$$
         \tfrac12 B_v(R_0-R_j)\le R_0-R_j,\qquad
                          B_v(R_0-R_j)\ge0 .
$$
改用 $-j$ 及正线性组合，得
$$
                        0\le B_v\mu\le2\mu .                        \tag{3}
$$
每个 $q$ 都是在格距极限后使用，只取固定有界报告。

这里用到 $G$ 非负、在盒上有正下界、逐点至多 $C|x-y|^{-\rho}$ 以及离对角连续。它从有限测度到 $L^1$ 有界，并把总质量有界的正测度集送到相对紧集。在 $|x-y|\le\delta$ 处作连续截断，所去部分的列积分至多 $C\delta^{3-\rho}$，截断后的算子连续地把测度弱收敛送到一致收敛。$I+Gv$ 在 $L^1$ 上可逆。确实 $Gv$ 紧，若 $u=-G(vu)$ 则迭代两次得 $u\in L^2$，因为差核的 $4/3$ 次矩可积。与 $\sqrt v$ 相乘后由 $G$ 半正定得 $\sqrt v\,u=0$，故 $u=0$。由紧算子的 Fredholm 择一定理可逆。这证明了 (2)，并保证与连续窗的对偶公式相符。

## 体积界

取开盒相对紧的小开集 $O$，$v$ 支在其中，$0\le v\le a |O|^{\rho/3-1}$。由核上界，$\sup_y\int_O G(x,y)\,dx\le C |O|^{1-\rho/3}$。故 $a$ 充分小时 $\sup Gv\le1/2$，这里 $Gv$ 指 $v$ 作为密度的势。对 (2) 两边乘 $v$ 积分，利用 $u\ge0$，
$$
             \int v u\,dx\le \tfrac12\int v\,d\mu .
$$
再看 $G$ 的列积分 $h(y)=\int_D G(x,y)\,dx$，有 $0<c_1\le h\le C_1$。由 (2)，
$$
          \int u\,dx
              =\int h v\,d\mu-\int h v u\,dx
                 \ge (c_1-C_1\sup Gv)\int v\,d\mu .
$$
在此处先把 $a$ 缩小到 $\sup Gv\le c_1/(2 C_1)$。另一方面 $u\,dx\le2\mu$，故 $\int u\,dx\le2\mu(D^\circ)$。对 $O$ 中任一紧集使 $v$ 在其上取允许的上限，使用平方为 $v$ 的光滑截断即可。可取固定 Gevrey 阶的截断，常数依赖各个紧集，不影响 (3)。由内外正则性得 (1) 第一式，特别在开盒上有一次可积密度 $r$。

现在 (3) 对任何有界非负可测 $v$ 和 $r\,dx$ 都成立。确实用一致有界的非负光滑内支权几乎处处逼近 $v$，可先对 $\sqrt v$ 作平滑截断再取平方。相应解 $u_j$ 满足 $0\le u_j\le2r$，由 (2) 及 $G$ 的紧性可取 $L^1$ 强收敛子列。过极限再由 (2) 的唯一性即得所述推广。

## 正势包络

对 $t>0$ 求
$$
                       u_t=G\big[t(r-u_t)_+\big] .
$$
在 $L^1$ 中非负函数且范数至多 $C_1 t\|r\|_1$ 的闭凸集上，右侧是到自身的连续紧映射。故由 Schauder 不动点定理有解。令 $v=t\mathbf1_{\{r>u_t\}}$，则 (2) 给 $u_t=B_v r$。由 (3)，$0\le u_t\le2r$。另一方面 $\nu_t=t(r-u_t)_+ dx$ 为正测度，
$$
      c_1\nu_t(D)\le\int_D u_t\,dx\le2\|r\|_1,\qquad
         \int_D (r-u_t)_+dx\le 2\|r\|_1/(c_1 t).
$$
沿 $t\to\infty$ 取 $\nu_t$ 在闭盒上的弱极限 $\nu$。于是 $u_t\to G\nu$ 在 $L^1$ 中成立，得 (1) 第二式。因 $\|r\|_1\le C_1\nu(D)$，核的正下界再给所述密度正底。

若给定的是一个仅有时间色的非负内支窗 $f$，在某个实点 $\lambda$ 沿该窗有简单零点，也可使用以上结论。先给 $f$ 加常数正时间窗 $\epsilon$，在 $\lambda$ 的小圆盘内跟踪唯一近根。梯度按圆周积分收敛，故极限仍在 $\mathscr H$ 上非负。它对 $f$ 取值一，只有时间分量，因而 (1) 中的内区质量严格为正。
