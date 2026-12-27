# 形式漂移的整闭包有收敛生成元

**研究推导，待复核。** 采用[横向有限检验](probe.md)的记号。$\overline{I_F}$ 指理想整闭包。即 $h$ 满足一份首一方程
$$
        h^d+c_1 h^{d-1}+\cdots+c_d=0,\qquad c_i\in I_F^i .
$$
这里仅对柱中心漂移的**形式**理想求整闭包。

## 结论

存在有限的 $n_*$，使一切 $n\ge n_*$ 有
$$
      \boxed{\qquad
                \overline{I_F}=H_n^R=H_n^S R .
             \qquad}                                                \tag{1}
$$
特别地，可取有限个收敛芽 $h=(h_1,\ldots,h_q)$ 生成 $\overline{I_F}$。漂移实则可取实生成元。对任一形式弧 $a$，有
$$
                  \operatorname{ord} F(a)=\operatorname{ord} h(a) .
                                                                    \tag{2}
$$
这保留了漂移沿曲线消失的重数。仅求[约化理想](reduced.md)时只知道两边相差不超过固定的倍数。

## 从整依赖到各阶检验

若 $p\in\overline{I_F}$，取 $R_j$ 中任一包含 $\mathfrak a_j R_j$ 的素理想，记商的分式域为 $k$。定义
$$
      R\longrightarrow k[[s]],\qquad
            f\longmapsto \sum_{i\ge0}(T_i f\bmod\mathfrak p)s^i ,
$$
这里控制只取到 $u_j$，其后各项置零。即使常数项不是原点，逐阶形式 Taylor 仍给环同态，因为每一阶都是有限导数的乘法公式。由[横向式 (1)](probe.md#只用解析系数)，
$I_F$ 的像包含于 $(s^{j+1})$。整依赖式中若 $p$ 的像阶数更低，则首一项是唯一最低项，矛盾。故各 $T_i p$，$0\le i\le j$，均在该素理想中。取交得 $p\in K_j^R$，从而在每个 $H_n^R$ 中。

## 有限个离散赋值

若 $I_F=0$，零阶已经足够。否则对 Noether 整环 $R$ 的非零真理想用 [Rees 赋值的存在定理，Swanson 定理 2.1](https://www.math.purdue.edu/~iswanso/reesvals.pdf#page=6)，有有限个在 $R$ 上非负的归一化离散赋值 $\nu$，使
$$
           p\in\overline{I_F}
       \quad\Longleftrightarrow\quad
           \nu(p)\ge\nu(I_F)\quad\text{对每个所取的 }\nu .
$$
删去 $\nu(I_F)=0$ 的项。取 $n_*=\max_\nu(\nu(I_F)-1)$。需注意这些赋值的中心可以不是极大理想。以下给出如何在这样的中心使用 Taylor 式。

固定一枚 $\nu$，令 $\mathfrak p=\{f\in R:\nu(f)>0\}$，$V$ 为赋值环的完成，剩余域 $k$，一致化参数 $s$。经复线性变量变换写 $x=(y,z)$，使 $A=\mathbb C[[y]]\to R/\mathfrak p$ 单射且有限，见[逐变量的形式首一化](../relative/family.md#一个局部化的素理想)。每枚 $z_i$ 模 $\mathfrak p$ 满足一份 $A$ 上首一多项式 $P_i$，约去 $(y)$ 后为 $z_i^{d_i}$。
确实 $(R/\mathfrak p)/(y)$ 是有限维局部代数，故 $z_i$ 在其中幂零。取 $R/\mathfrak p$ 的一组模 $(y)$ 成基的有限生成元，对 $z_i$ 的乘法提升为其上的矩阵，取特征多项式即可。

$A$ 的非零元在 $V$ 中全为单位。可选 $k\to V$ 的系数域截面，使 $K=\operatorname{Frac} A$ 的元素取原来的提升。先在 $k/K$ 取超越基任意提升，得到纯超越部分的截面。其余扩张在特征零可分，每次扩一枚代数元，最小多项式模 $s$ 有指定单根，逐次 Newton 提升到 $V$。按极大延拓即可。于是写 $V=k[[s]]$ 时，$y$ 是常值，$A$ 的每一项也是常值。

记 $x$ 在此环中的像为 $a+\sum_{l\ge1}v_l s^l$，其中 $a$ 是模 $\mathfrak p$ 后的坐标。对所有 $f\in R$，记 $\overline f$ 为 $R\to k$ 的像。则
$$
      f\ \text{在 }V\text{ 的像}
            =\sum_{m\ge0}
                  \left.(\overline{T_m f})\right|_{u_l=v_l}s^m .
                                                                    \tag{3}
$$
横线只作用于多项式系数。对于 $A[z]$ 这由普通多项式展开即得。任给阶数 $M$，将 $f$ 对各 $P_i^{M+1}$ 依次作形式 Weierstrass 除法，得
$$
          f=f_0+\sum_i P_i^{M+1}f_i,\qquad f_0\in A[z] .
$$
各多项式只涉及自己的 $z_i$ 与 $y$，所以已消掉的变量仍只有有限次数。除法余外的项在 (3) 左端有 $s^{M+1}$ 因子，右端也有，因为 Taylor 同态送每个 $P_i$ 到常数项为零的级数。故比较 $f_0$ 至 $M$ 阶即够，证明 (3)。这一步不能只把形式级数的每个单项式代入非零常数项后直接求和。

## 收回有限检验

记 $j=\nu(I_F)-1$。以 $R\to k$ 和 $u_l\mapsto v_l$ 给 $R_j\to k$。由 (3)，$T_i F$ 在这里对 $0\le i\le j$ 皆为零。按[横向根式](probe.md#只用解析系数)此映射杀掉 $\mathfrak a_j$。若 $p\in H_n^R$ 且 $n\ge n_*$，则 $p\in K_j^R$，故 $T_i p$ 到同阶全消失。再由 (3)，$\nu(p)\ge j+1$。对每个赋值作此比较得 (1)，其中最后的等式是[完成正合 (2)](probe.md#有限检验的理想)。

由共轭对称和有限生成得实生成元。将各生成元的整依赖式代入弧，按第一节的阶数比较，再用 $I_F\subset(h)$，得 (2)。没有估算 $n_*$，也未要求 $\overline{I_F}=I_F$。
