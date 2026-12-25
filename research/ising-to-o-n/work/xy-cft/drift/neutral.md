# 最高荷的 Ginibre 比较给出中性点裂

**研究推导，待复核。** 在[等幂点裂](path.md)的非高斯伸缩协变场上，仍假设 $a=b_2$。置 $c=1-1/d$，复磁场二点 $G(x,y)=|x-y|^{-2\Delta}$。写
$$
     E(x,y)=\Re[Z(x)\bar Z(y)]-G(x,y)
$$
为两枚互异位置的中性偶极，按分离磁矩或平面反射态理解。没有在原欧氏样本上把 $Z(x)$ 逐点定义。

## 结论

对互异的 $x,y,u,v$，写
$$
 P=G_{xy}G_{uv},\qquad Q=G_{xv}G_{uy},\qquad R=G_{xu}G_{yv} .
$$
有
$$
 \boxed{\qquad
    \frac c2(Q+R)\le \langle E(x,y)E(u,v)\rangle
         \le\frac12\langle Z(x)Z(y)\bar Z(u)\bar Z(v)\rangle .
          \qquad}                                                    \tag{1}
$$
对任意正时间点 $x$，当两枚腿趋于 $x$，$E$ 的平面反射向量有强极限 $N(x)$。它在内部 $O(2)$ 下不变，权为 $2\Delta$，且
$$
    \langle N(x)N(u)\rangle=cG_{xu}^2,\qquad
    \langle N(x)Z(u)\bar Z(v)\rangle=cG_{xu}G_{xv}.                  \tag{2}
$$
第二式先按极限读出，存在分隔平面时亦为与强反射态的配对。特别 $d>1$ 时中性标量与同号点裂同时保留。

以 $A_k$ 为同号点裂，$1\le k\le d$，则
$$
 \boxed{
 \langle A_k(x)\bar A_k(y)N(u)\rangle=
 b_k G_{xy}^{k-1}\frac{k(d-k)}d G_{xu}G_{yu}.}                         \tag{3}
$$
所以 $N$ 对最高荷三点严格为零，对普通单腿非零当且仅当 $d>1$。这是先在同号端点裂然后在中性端点裂的结论，未把 $N$ 认定为任何指定的格点能量密度。

## 全部同号荷的单偶极插入

令 $S=\langle Z(x) Z(u)\bar Z(y)\bar Z(v)\rangle$。由[四位置分解 (1)–(2)](rectangle.md)比较 $X^k UY^k V$ 的系数，得到
$$
  \frac{\langle A_k(x) Z(u)\bar A_k(y)\bar Z(v)\rangle}
        {b_kG_{xy}^{k-1}}
       = k S-(k-1)P-\frac{k(k-1)}d Q .                              \tag{4}
$$
确实不取四次项时贡献 $(d-k)(P+kQ)/d$，取一枚四次项时贡献 $k\bar k/d$，这里 $\bar k=d S-(d-1)(P+Q)$ 是该文参数的均值。不能取两枚四次项。

在格点上，对任意两张整数荷表的余弦，用[双角 Ginibre 比较](../../infrared/scale.md)得协方差非负。第一张表为靠近 $x$ 的 $k$ 枚正腿和靠近 $y$ 的 $k$ 枚负腿，第二张为 $u-v$。先取互异点的格距极限，再将各同号团分别点裂。由[多处点裂](joint.md)，得
$$
    0\le
     \frac{\langle A_k(x)\bar A_k(y)E(u,v)\rangle}{b_kG_{xy}^{k-1}}
    = k\langle E(x,y) E(u,v)\rangle-
                      \frac{k(k-1)}{2d}(Q+R).                       \tag{5}
$$
这里对 $u,v$ 的交换取平均，虚部由内部反射消去。取 $k=d$ 即得 (1) 左侧。一般 $k$ 的式子还给出随两层荷数变化的确切系数。

## 正交分量的亏损

写 $Z=X+\mathrm iY$，$X,Y$ 二点各为 $G/2$。由内部旋转的四阶恒等式，
$$
  \tfrac12\langle Z(x) Z(y)\bar Z(u)\bar Z(v)\rangle
       -\langle E(x,y)E(u,v)\rangle
        =4\left(\tfrac14 P-\langle X(x)X(y)Y(u)Y(v)\rangle\right).
                                                                         \tag{6}
$$
右侧由[异色比较](../../os/cluster.md)非负。这给出 (1) 右侧。只要 $x,y$ 趋于某一位置而远侧 $u,v$ 固定，由[单端分解](collision.md#一端取点另一端保留全部磁腿)，上界和下界同趋于 $cG_{xu}G_{xv}$。两对同时趋于不同的点时，由[双端点裂](collision.md)也有同一结论。这时 (6) 中的绝对亏损趋零，虽各乘积可能发散。

对一张固定镜面的两侧，把后一个极限用于平方项和交叉项，得到反射 Cauchy 性。两枚近腿也可各取支撑收缩的非负光滑概率窗，扣去实际的二点项，因积分线性且 (1) 在两端间隙固定时一致有界。平移旋转与伸缩给 $N$ 的变换律。内部反射给 (2) 第二式的虚部为零。最后把同一极限用于 (5)，得 (3)。
