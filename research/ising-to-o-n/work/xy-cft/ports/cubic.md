# 三维整表的三次预测和严格超过四次的信息损失

**原格推导，待复核。** 三维最近邻零场自由 XY，$\beta_\chi$，假设 W 和 H。在[消矩表](ratio.md#消矩表和一次条件比较)的同尺度几何中，每单位立方体只限制中心数，允许整个**三维体积**。每窗消去充分高的固定次数。将[二维三次预测](../winding/jet.md)中的普通 Hermite 尾改为相对同协方差高斯的尾，保留外面的其它同档报告，得到以下估计。

## 结论

实际读 $n$ 枚
$$
              Y_i(t)=\sqrt t\,U_i+Z_i,\qquad i\in I,\qquad
                                      0\le t\le\lambda .
$$
仍用格长 $h$ 为位置单位，$T$ 是离全部中心至少 $Rh$ 格步的完整真记录或其私有处理。记 $C=E UU^{\mathsf T}$，$\Sigma_t=I+tC$，$K=\kappa_4(U)$ 为四点累积量。取[带根 Wick 张量](cluster.md#结论)的 $b_0<1$。对充分小 $\lambda$，若 $R\ge 4\lambda^{-b_0}$，则有固定 $\epsilon>0$ 使
$$
   \boxed{\quad
         I(T:Y(\lambda))\le C_* n\lambda^{4+\epsilon} .
         \quad}                                                    \tag{1}
$$
而在无外端限制下有
$$
   \boxed{\qquad
      D_{\rm KL}(\mathcal L(Y(\lambda))\Vert N(0,\Sigma_\lambda))
          =\frac{\lambda^4}{48}\|K\|_{\rm HS}^2
                                +O(n\lambda^{4+\epsilon}) .
      \qquad}                                                      \tag{2}
$$
所有常数独立于 $h,R,n$。允许将任意固定的 $[0,1]$ 系数并入各个 $U_i$，故可取非均匀强度。例子是沿任意方向用充分高阶格差的单色或两色自旋，或边长 $h$ 的磁窗平均作相同消矩处理。只须一般的窗大小、中心重数及消矩条件。

当 $n\lesssim R^3$，取 $3/(4+\epsilon)<\theta<3/4$、$\lambda=R^{-\theta}$，整张报告与全部远端的互信息按幂趋零。若另有 $\|K\|_{\rm HS}^2\gtrsim n\asymp R^3$，它本身相对同协方差高斯的熵却趋于无穷。这里 (1) 涉及全部可测检验，没有从 (2) 的高斯比较直接扣出 (1)。

## 低阶系数和确定三次项

固定一根 $i$，取 $l=\lambda^{-b_0}$，$D$ 为以该根为心、距离至多 $l$ 的所有指标，$E=I\setminus D$，$X=(T,Y_E(t))$。本节矩阵只取 $D$ 内的子表。写
$$
     A_t=\sqrt t\, C\Sigma_t^{-1},\qquad
     K_{i,P}=E:U_i U_P:\quad(P\in D^3),
$$
并令 $H_{k,t}(y)$ 表按 $\Sigma_t$ 扣除的 Hermite 张量，即 $\exp(z\cdot y-z^{\mathsf T}\Sigma_t z/2)$ 在零的 $k$ 次导数。置
$$
    B_{i,t}(y)=\frac{t^{3/2}}{6}
                \left\langle(\Sigma_t^{-1})^{\otimes3}K_i,\,
                                      H_{3,t}(y)\right\rangle .
$$
实际预测有
$$
  \boxed{\qquad
    \|E[U_i\mid X,Y_D(t)]-(A_tY_D(t))_i-B_{i,t}(Y_D(t))\|_2
                                 \le C_*\lambda^{3/2+\epsilon_1}.
        \qquad}                                                    \tag{3}
$$
$\epsilon_1>0$ 固定。两项确定预测均只用局部子表，不读 $X$。

先说明
$$
        \|K_i\|_{\ell^2(I^3)}\le C,\qquad
        \|(K_{i,P})_{P\notin D^3}\|_{\ell^2}\le C l^{-c}.
                                                                    \tag{4}
$$
在[带根 Wick 张量的远组计算](cluster.md#一枚真壳上的费用)中，只取至少一枚标签距根在 $l/2$ 和 $l$ 之间的三元组，根组外必有一枚。该处在减去无条件均值**以前**就取得 $C\lambda^{3/2+\epsilon}$ 的上界。故相应确定表的范数至多 $C\lambda^\epsilon$。把 $l$ 换成任意大的二幂并在该证明中取 $\lambda=l^{-1/b_0}$，无需外端，按距离档求和给 (4)。有界档直接用单窗矩。中心在当前盒内离盒心不超过 $l/4$ 时同样可用全表行界。

令 $Q_t=N(0,\Sigma_t)$。以 $p_t(X,y)$ 及 $r_t(X,y)$ 分别为给定 $X$ 后 $Y_D(t)$ 的密度及插入 $U_i$ 后的有号密度，参考 $Q_t$。取
$$
                  D_t=r_t-(A_t y)_i\,p_t .
$$
对每个 $k$ 及 $P\in D^k$ 有精确等式
$$
       \int D_t H_{k,t,P}\,dQ_t
                =t^{k/2}\sum_{j\in D}(\Sigma_t^{-1})_{ij}
                                      E[:U_j U_P:\mid X].          \tag{5}
$$
确实给定真场，$H_{k,t}$ 的均值是 $t^{k/2}:U^{\otimes k}:$。根乘到 Wick 词外会另给每个标签一项 $C_{i,j_a}:U_{P-\{j_a\}}:$。在 $y$ 中同一运算以 $\Sigma_t$ 取代 $C$，因 $A_t\Sigma_t=\sqrt t C$，各次项正好消去。剩余根矩阵为 $I-\sqrt t A_t=\Sigma_t^{-1}$。

选择固定 $k_*\ge4$ 足够大，满足
$$
                   (1-a b_0) k_*/2>3,
$$
其中 $a$ 为[升精度的参数](cluster.md#结论)。先只看 $0\le k\le k_*$。由高阶消矩，$\Sigma_t^{-1}-I$ 的绝对行和至多 $C t$，并可带上任意预先指定的固定位置幂 $(1+d(i,j))^A$。这是用 $C$ 行和的同阶界及小 $t$ 下的 Neumann 级数，权满足三角乘积界。故 (5) 中距根大于 $l/4$ 的 $j$ 可用 $C_k l^{3k/2}$ 的普通张量范数上界，费用小于所需的固定负幂。其余 $j$ 的条件系数由[带根估计 (1)](cluster.md#结论)控制。第三级扣去 $t^{3/2}K_i$ 时，$\Sigma_t^{-1}-I$ 作用于确定表另付 $O(t^{5/2})$，由 (4)。因此 (5) 中所有这些低阶系数与 $B_{i,t}$ 的对应系数之差，在 $L^2(P_X;\ell^2(D^k))$ 中至多 $C\lambda^{3/2+\epsilon_2}$，某个 $\epsilon_2>0$。此处用 $Q_t$ 的 Hermite 等距，$B_{i,t}$ 只在三级有上述系数。

## 只在好集上降精度

若未截断的似然没有二阶界，不能直接用 (5) 以外的全阶尾。保持 $X$，在 $D$ 中先读 $s=l^{-a}$，再用独立高斯降到 $t$。高精度密度 $p_s$ 的好集 $\mathcal A=\{1/2\le p_s\le2\}$ 的补集在真实律下小于任意负幂，由[整盒似然比 (4)](ratio.md#按到根的距离升精度)得到。令 $p_t^\circ,r_t^\circ,D_t^\circ$ 为在**高精度**乘入 $\mathbf1_{\mathcal A}$ 后的各个量。相对于 $P_X\otimes Q_s$，
$$
             \|p_s^\circ\|_2+\|r_s^\circ\|_2\le C .
$$
前者由截断，后者由 $|r_s|^2\le p_s^2 E[U_i^2\mid X,Y_D(s)]$ 及高精度真实矩得到。$X$ 的律不变。

在参考实验下，$y_s\mapsto\sqrt{t/s}\,y_s+\sqrt{1-t/s}\,N$ 将 $Q_s$ 送到 $Q_t$。白化后的最大奇异值至多 $C\sqrt{t/s}\le C\lambda^{(1-a b_0)/2}$，所以密度在第 $k$ 阶的二阶范数至多乘其 $k$ 次方。对 $(A_t y)_i p_t^\circ$ 再用一次高斯乘法，第 $k$ 阶只去 $k\pm1$，代价至多 $C\sqrt{k+1}$。故 $D_t^\circ$ 在 $k_*$ 以上所有阶的二阶余量至多 $C\lambda^3$。低阶与未截断的系数之差只含 $\mathbf1_{\mathcal A^c}$，其在 $L^2(P_X;\ell^2)$ 中小于任意负幂，因固定阶 Hermite 张量在实际律的一切固定阶矩只按 $l$ 的固定幂增长。由 $\Sigma_t\succeq I$，把系数范数换成在 $Q_t$ 下的函数范数不再放大。结合 (5) 即得
$$
           \|D_t^\circ-B_{i,t}\|_{L^2(P_X\otimes Q_t)}
                                 \le C\lambda^{3/2+\epsilon_3}.      \tag{6}
$$

改回真实后验时，$D_t^\circ/p_t$ 与 $D_t/p_t$ 的差在真实二阶中小于任意负幂。事实上这份差等于在给定 $X,Y_D(t)$ 后对 $(U_i-(A_tY_D(t))_i)\mathbf1_{\mathcal A^c}$ 的条件期望。对低精度也用[整盒似然比 (4)](ratio.md#按到根的距离升精度)，在 $|p_t-1|\le l^{-c}$ 上以 (6) 加 $C l^{-c}\|B_{i,t}\|_{L^2(Q_t)}$ 控制真误差。由 (4)，$\|B_{i,t}\|_{L^2(Q_t)}\le C t^{3/2}$。低精度坏集按任意负幂和固定阶真实矩处理即可，得到 (3)。

## 两个熵量

(3) 同时用于给 $T$ 和不给 $T$，两次都保持盒外高斯报告。由[整端信息的导数](../winding/erase.md#积分精度)，
$$
      I(T:Y(\lambda))=\frac12\int_0^\lambda
          \sum_i E|E[U_i\mid Y(t),T]-E[U_i\mid Y(t)]|^2 dt .
$$
即得 (1)。

在 (2) 中无 $T$，用[真实与高斯预测差 (3)](matched.md#真实预测和高斯预测的差)对整个表从零到 $\lambda$ 积分。全表最优线性预测与 (3) 中局部线性预测的二阶差至多 $C_A l^{-A}$，$A$ 可预先指定充分大。确实局部预测作为全表预测在局部线性空间上的投影，误差不超过把全表预测的远系数截去所付的费用，后者由 (5) 后面的带权行和给出。再次用低精度似然比及 (4)，得
$$
 \begin{aligned}
       E|B_{i,t}(Y_D(t))|^2
          &= \tfrac{t^3}{6}
               \langle K_i,(\Sigma_t^{-1})^{\otimes3} K_i\rangle
                                         +O(\lambda^{3+\epsilon_4})\\
          &= \tfrac{t^3}{6}\sum_{P\in I^3}K_{i,P}^2
                                         +O(\lambda^{3+\epsilon_5}) .
 \end{aligned}
$$
第一行用整个高斯三阶 Hermite 多项式的二阶矩，坏集用按 $l$ 多项式增长的固定高矩。第二行把 $D^3$ 换回全表时用 (4)，且 $\|\Sigma_t^{-1}-I\|\le Ct$。代回 (3) 并对误差作 Cauchy，逐根积分，$\tfrac12\int_0^\lambda t^3/6\,dt=\lambda^4/48$。这证明 (2)。

这里的消矩次数必须先取充分大而固定。没有对未消矩的整张三维点表声称 (1)，亦未把熵展开推广至有任意强度旧表的情况。
