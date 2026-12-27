# 中性差超过对齐二荷的判别式

**有限图推导，待复核。** 用[任意边相位的双角展开](../../lee/phase/rayleigh.md)记录一个实二阶矩阵。每份重数上若其特征根为实数，便可逐项得到[闭半圆的中性差界](../risk/half.md)。一般角表上只需支付出现非实根的部分。给出这种重数的几何限制及四枚边界半边就会出现的例子。未将逐项反例当成总和的反例。

## 矩阵和计数律

任意有限铁磁圆周模型。内部角在 $V$，外端 $B$ 固定，删除外端间的边。用[原路的两个矩阵](orthogonal.md#两个-gram-矩阵) $G,g$ 表外角全零及任意指定的 $\xi$ 下的实点积。另记 $M_{ij}=E_+\cos(\theta_i+\theta_j)$，$D_{ij}=G_{ij}-g_{ij}$。取内点 $i,j$。令 $u(t)=(\cos t,\sin t)^{\mathsf T}$，对每个外端取 $\varphi_b=\xi_b/2$ 的任一半角分支。在其余顶点按积 Haar 积分，对边重数 $n_e\ge0$ 定义
$$
  K_n=\int u(\varphi_i)u(\varphi_j)^{\mathsf T}
         \prod_{e=xy}\cos(\varphi_x-\varphi_y)^{n_e}\,d\varphi_V,
        \qquad c_n=\prod_e\frac{(2J_e)^{n_e}}{n_e!}.
$$
半角改支至多改变 $K_n$ 的公共号。写 $\mathscr Z=Z_+ Z_\xi$，$\operatorname{disc}K=(\operatorname{tr} K)^2-4\det K$。

有
$$
 \boxed{\qquad
      2M_{ij}-D_{ij}=\frac{2}{\mathscr Z}
                   \sum_n c_n\operatorname{disc}K_n,\qquad
      G_{ij}+M_{ij}=\frac{2}{\mathscr Z}
                   \sum_n c_n\|K_n\|_{\rm HS}^2 .
       \qquad}                                                     \tag{1}
$$
事实上，两份角分别写成 $\varphi-\psi,\varphi+\psi$，$\psi$ 的外端取同一组半角。合并每条边的指数后展开，给 $c_n$ 乘两份相同单层权。写
$K_n=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$。则按 $c_n/\mathscr Z$ 求和时，$G_{ij},g_{ij},M_{ij}$ 的被积项依次是
$$
   (a+d)^2+(b-c)^2,\quad
   (a+d)^2-(b-c)^2,\quad
   (a-d)^2+(b+c)^2 .
$$
展开即得 (1)。

若 $G_{ij}+M_{ij}>0$，按第二式右端归一取概率 $\pi^\xi_{ij}$。否则 $D_{ij}=M_{ij}=0$。因为 $(-\operatorname{disc}K)_+\le2\|K\|_{\rm HS}^2$，
$$
             D_{ij}\le 2M_{ij}
                   +2(G_{ij}+M_{ij})
                            \pi^\xi_{ij}(\operatorname{disc}K_n<0).  \tag{2}
$$
无需使用有号图的配分比作额外上盖。

## 引起负判别式的连通部分

只保留 $n_e>0$ 的边，各按 $n_e$ 枚副本计。接外端的边在内图只保留一枚带该外角的半边；外端不使内图分量相连。以下是负判别式的必要条件。

* $i\ne j$，二者在同一内图分量 $L$。否则 $K_n$ 对称或秩至多一，均只有实特征根。
* $L$ 接到的实际角不在同一闭半圆。因此至少有三种不同方向，且边界半边总数至少四。确实旋转共同坐标后，如能把全部对应半角选在第一象限，$L$ 的局部矩阵逐项非负。将内边的点积按坐标展开后，单点的实坐标矩不是零就是非负数。其它分量仅乘一个实标量。对逐项非负的二阶实矩阵有 $(a-d)^2+4bc\ge0$。半边总数须为偶数，因为 $L$ 的全部内角同时转过 $\pi$ 保持测度，且两标记共同反号不改矩阵。
* 从 $i,j$ 各有一条到边界半边的路，两路不能共用内点。否则按顶点版 Menger 定理，存在单个内点 $v$，两根到所有边界半边的路都经过 $v$。这里给每枚半边单独补一个终端，或在新汇点前用不限制容量的边结束，顶点容量只设在内点，允许割去 $i$ 或 $j$。固定 $v$ 的角，先积分去掉 $v$ 后含有标记的各分量。它们不带边界半边，故可同时关于 $v$ 的方向反射所有角。反射改变 $\sin(\varphi_i-\varphi_j)$ 的号。即使一个标记就是 $v$ 结论仍成立。故 $b=c$，排除负判别式。

这里的两路仅断言存在。未说明在独立随机配对后仍能看到它们。

四枚就能出现。只取一条内边 $ij$。在 $i$ 接两枚半边，半角为 $0,\pi/2$；在 $j$ 接两枚，半角为 $\pi/4,-\pi/4$。五条边重数都为一，强度皆正。按
$$
 \int uu^{\mathsf T}(u\cdot v)(u\cdot w)\,d\varphi
    =[(v\cdot w)I+vw^{\mathsf T}+wv^{\mathsf T}]/8
$$
依次积分，有
$$
       K_n=\frac1{64}
          \begin{pmatrix}0&1\\1&0\end{pmatrix}
          \begin{pmatrix}1&0\\0&-1\end{pmatrix}
         =\frac1{64}\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$
故 (2) 所用的判别式单项界达到等号。这里两点的实际外场可分别相消，这张重数表却仍有负判别式。若先合并同点的外场后再展开，得到的是另一张表；不能从这一项推断总差超过 $2M_{ij}$。

## 普通边重数的比较

对任意非负 $t_e$，下标 $t$ 指全体边强改成 $t_e J_e$。由 (1)
$$
 E_{\pi^\xi_{ij}}\prod_e t_e^{n_e}
    =\frac{Z_{+,t} Z_{\xi,t}}{Z_+ Z_\xi}
                        \frac{G_{ij,t}+M_{ij,t}}{G_{ij}+M_{ij}} .
                                                                    \tag{3}
$$
当各 $t_e\le1$ 时右端至少为全正角的同一生成函数；当各 $t_e\ge1$ 时则至多为全正值。只须用[增键比较](../../lee/phase/rayleigh.md#任意偏移的比较)分别处理 $Z_{\xi,t}/Z_\xi$。

还有所有混合下降阶乘矩
$$
  E_{\pi^\xi_{ij}}\prod_e\binom{n_e}{k_e}
        \le E_{\pi^+_{ij}}\prod_e\binom{n_e}{k_e} .                  \tag{4}
$$
对 (3) 在全一处取导数。第一部分 $Z_{+,t}(G_{ij,t}+M_{ij,t})$ 的所有混合导数非负，展开为非负系数的全正 Fourier 矩即可。另一部分 $Z_{\xi,t}/Z_\xi$ 的每份导数是所选边余弦的乘积期望再乘键强的幂，展开后由[全对齐比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)按模上盖到全正值。乘积求导即得 (4)，并非对生成函数的单侧大小直接取高阶导数。

(4) 可以估计指定边表的出现，但没有推出对任意递增事件的随机序。尤其在空间上求和大量可能相交的路线后，(2) 所需坏表概率还没有一致上界趋零。
