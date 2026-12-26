# 正交场的二次代价与逐路比较

**研究推导，待复核。** 在[折叠后的协方差比较](axis.md#任意实向场的协方差)中，若读数都沿新加的正交场方向，可以保留两种场之间的偶数次配对。代价在零夹角曲率很小时从线性降为二次，同时保留当前开路对新探针的零场压强损失。

## 有限图结论

取有限铁磁 XY 图，$h,w$ 都是非负权。记 $Z(h,w)$ 为场项 $X_h+Y_w$ 的配分，$Z(h)=Z(h,0)$，$P(w)=\log(Z(w)/Z(0))$，$K_h$ 为场项只有 $X_h$ 时的横向核。设
$$
        T=h^{\mathsf T} K_{h+w} w,\qquad
        R=\frac{Z(h)Z(w)}{Z(0)Z(h,w)} .
$$
则
$$
                 1\le R\le I_0(2T)\le e^{T^2}.                       \tag{1}
$$
$I_0$ 为零阶修正 Bessel 函数。对非负端权 $a,b$，在 $X_h$ 背景抽[实色横向开路](vacuum.md#记号与抽路)，未归一测度为 $\mu_{ab,h}$，其质量为 $K_h(a,b)$。$P_p$ 指该路后余振幅 $p$ 所给的零场增压，已把振幅写入边及源的读数。则
$$
 \boxed{\quad
 0\le\operatorname{Cov}_{(h,w)}(Y_a,Y_b)
  \le I_0(2T)\cosh(4T)
       \int e^{-[P(w)-P_p(w)]}\,d\mu_{ab,h}(p) .
       \quad}                                                       \tag{2}
$$
特别右侧不超过 $e^{9T^2}K_h(a,b)$，无须 $G(w,w)$ 有界。若只用 $T\le w\cdot m(h)$，取 $w$ 缩小到零，二次项常数不及直接逐系数的[四点估计](axis.md#四点估计)。

## 角配分的切线

把 $h,w$ 间夹角的余弦记为 $c$，配分记为 $F(c)$，故 $F(0)=Z(h,w)$，$F(1)=Z(h+w)$。由[相对角零点](../../lee/phase/angle.md#相对转角的零点)，$\log F$ 在 $[-1,1]$ 上凹，零点截断中
$$
      \frac{F'(0)}{F(0)}=\sum_j\frac{p_j}{1-p_j}
                  \le2\sum_j p_j=2\frac{F'(1)}{F(1)}
$$
因为 $0\le p_j\le1/2$。通过截断极限，记 $Q=F'(0)/F(0)$，有
$$
             0\le Q\le2T,\qquad F(c)\le F(0)e^{Qc}.
$$
对相对转角作均匀平均。由[角平均的 Ginibre 下界](../../lee/phase/angle.md#反向控制与等价判据)，平均值至少是 $Z(h)Z(w)/Z(0)$。切线上界的平均值为 $F(0)I_0(Q)$。这给出 (1) 的上界，最后用 Bessel 级数。下界即正交负关联。

给定余振幅 $p$，用下标 $p$ 表示在该图上取值。例如 $F_p(c)$ 是余图角配分。两枚标签的曲率有 $T_p\le T$，由[相位单调性](../../lee/phase/rayleigh.md)逐边及标签比较，故 $Q_p\le2T$。于是
$$
 \frac{F_p(1)F(1)+F_p(-1)F(-1)}{2}
      \le F_p(0)F(0)\cosh(Q+Q_p)
      \le F_p(0)F(0)\cosh(4T).                                     \tag{3}
$$

## 留下偶数次外腿

以 $h$ 背景的独立两份副本计算。协方差乘 $F(0)^2/Z(h)^2$ 恰为
$$
             \tfrac12\langle
               \delta Y_a\delta Y_b e^{\Sigma Y_w}\rangle .
$$
按[折叠后配方向](axis.md#先折叠后配方向)，此式非负。奇数枚 $\Sigma Y$ 的项因反射为零，偶数枚可全改为 $\Sigma X$ 从上估计。因此它不超过
$$
  \tfrac12\langle\delta Y_a\delta Y_b\cosh(\Sigma X_w)\rangle
        =\frac{K_{h+w}(a,b)F(1)^2+
                 K_{h-w}(a,b)F(-1)^2}{2Z(h)^2}.
$$
第二项场可有不同符号。对任一实纵场，逐项展开仍可抽出连接 $a,b$ 的唯一横向路，剩余纵场只进入余图配分。亦可由[纵腿抽取](vacuum.md#记号与抽路)直接对 $e^{\pm X_w}$ 求和。故对 $\sigma=\pm1$，
$$
        K_{h+\sigma w}(a,b) F(\sigma)
            =Z(h)\int \frac{F_p(\sigma)}{Z_p(h)}\,d\mu_{ab,h}(p).
$$
合并 (3) 得
$$
     \operatorname{Cov}_{(h,w)}(Y_a,Y_b)
        \le\cosh(4T)\int
            \frac{F_p(0)/Z_p(h)}{F(0)/Z(h)}\,d\mu_{ab,h}(p).
$$
在分子用余图的正交负关联，在分母用 (1)，即得 (2)。此式没有将给定外端的横向路与带正交场后的路认同。
