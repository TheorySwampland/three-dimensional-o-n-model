# 二荷的格点两腿系数与无窗反射逼近

**定理，研究推导待复核。** 在[增长纪录](record.md)的三维最近邻零场自由 XY，$\beta_\chi$，取同一正下密度合格集 $\mathcal R$。不另假设全格距极限、共形律或三荷二点估计。存在确定的 $\Lambda:\mathbb Z^3\to[1,\infty)$，$\Lambda(0)=1$，满足对合格 $r\ll R$，
$$
 \begin{split}
            d_r\Lambda(w)&\asymp1\qquad (|w|\asymp r),\\
  \boxed{\quad
    \frac{d_r}{b_R}
       \big\|z_u z_v-\Lambda(u-v)z_o^2\big\|_{\rm ref}
              \ \lesssim\ \big(1+\log(1+m(r,R))\big)^{-1/2}
           \quad}                                                  \tag{1}
 \end{split}
$$
其中 $|u|,|v|\lesssim r,\ |u-v|\asymp r$，$o=0$，反射面过 $R e_1/2$ 且法向为 $e_1$，$m(r,R)$ 是严格居中的合格尺度数。$u,v$ 可依 $r,R$ 变化，允许一枚腿在原点。另有对外团 $Q$ 的结论，见 (5)。

## 平移不变的系数

以 $K(y)=C(2y-2o)$，对固定格点位移 $u,v$ 定义
$$
            \Lambda(u-v)=\lim_{\substack{R\to\infty,\ R\in\mathcal R\\
                                           |y|\asymp R}}
                              \frac{F(u+v,2y)}{K(y)} .               \tag{2}
$$
两枚腿不重合时由[双腿系数 (2)](record.md#原格结论)及该文最后的方向推广得出。具体地，移动两枚标签到距原点正距，使它们满足一份固定合格半径的分离条件，权取单表上的点质量。常数可依赖两点。把两枚标签移回原位不改极限，因为可把平移转给 $y$，分母之比趋一。两点重合时也由分母的位移估计即得。若改变合格条件的固定参数，只要两种集合的并集仍满足某一固定参数的条件，即可用并集取限，故 $\Lambda$ 不变。

这份系数有下列性质。
* 它是偶函数，立方对称，满足 $\Lambda(u+v)\le\Lambda(u)+\Lambda(v)$。最后一式在 (2) 前用[无系数裂腿三角](../pole/split.md#裂腿三角和短段)，固定位置的普通二点分母在远处之比趋一。
* 核 $\Lambda(u-v)$ 条件负定。用[按两个二点作合同的负半定性](modulus.md#统一有界的-hilbert-空间分解)，取外端 $Q=2y$。再乘以共同的 $G(y)^2/K(y)$ 并送到 (2) 的极限即可。特别用一对点质量之差得 $\Lambda\ge1$。
* 对任一有号坐标轴或面对角方向 $h$，若 $v\cdot h\ge0$，则
$$
                   \Lambda(v+jh)\ge\Lambda(v)\qquad(j\ge0).
$$
  在 (2) 中取 $y$ 沿 $h$，用[单腿反射](modulus.md#沿有投影间隙的方向)逐步移动即可。

故对一切 $w$，
$$
           \Lambda(|w|e_1)\le\Lambda(w)
                                  \le\Lambda(|w|_1 e_1).            \tag{3}
$$
第一项因 $|w|$ 是最大范数。第二项先把分量按绝对值从大到小放在正八分体，再沿 $e_1-e_2,e_1-e_3$ 把两个较小分量全部移至第一坐标。特别轴值递增且次可加。

按[两团上界](relay.md#只在指定的几个半径使用裂腿)，$d_r\Lambda(w)\lesssim 1$ 在 $|w|\lesssim r$ 上成立。对 $|w|\asymp r$，取两座固定小比例分离盒，两盒间的任意位移 $w'$ 都满足 $|w'|_1\le |w|$。由[两盒系数的下界](record.md#消除外端)，$d_r\Lambda(w')$ 的平均有统一正下界，(3) 即给 (1) 的第一行。有界 $r$ 可直接用 $\Lambda\ge1$。另由[分裂一腿 (1)](modulus.md)，对 $|w|\asymp r,\ 1\le |w'-w|=l\le |w|/2$，
$$
             d_r|\Lambda(w')-\Lambda(w)|
                         \lesssim\frac1{1+\log(r/l)}                \tag{4}
$$
在 $l/r$ 充分小时成立，其余位置按有界性并入常数。

## 在原格除去内窗

取 $|y|\asymp R$，$Q=2y$ 或 $Q=y'+y''$，$y',y''\in y+Q_{C_0r}$，分别取 $d_Q=1$ 或 $d_r$。记 $m=m(r,R)$。对 (1) 中的 $u,v$，
$$
        \boxed{\quad
     \big|F(u+v,Q)-\Lambda(u-v)F(2o,Q)\big|
           \ \lesssim\ \frac{b_R^2}{d_r d_Q}
                       \frac1{1+\log(1+m)} .
              \quad}                                                \tag{5}
$$

先平移内团使 $u,v$ 各自距原点 $\asymp r$。由[整团平移 (3)](modulus.md#统一有界的-hilbert-空间分解)，归一误差只增加 $O(r/R)$。取 $\delta=c(1+m)^{-1/24}$，$c>0$ 固定充分小。在 $u,v$ 周围半径 $\lfloor\delta r\rfloor$ 的格盒上独立均匀平均，表权 $\pi$ 至多 $C\delta^{-6}r^{-6}$，允许单点盒。式 (5) 的有号左侧在平均前后的改变量，除以 $b_R^2/(d_r d_Q)$ 后，由 (4) 和[位置连续模](modulus.md)至多为
$$
                       C\left((1+\log(1/\delta))^{-1}+r/R\right).
$$

由 (2)，在每个固定的 $r,\pi$ 下有 $\lambda_{r,\pi}=d_r\sum_T\pi(T)\Lambda(u_T-v_T)$，其中 $T=u_T+v_T$。把[双窗误差 (2)](record.md#原格结论)用在 $\delta^6\pi$，则该平均后的归一误差至多为
$$
             C\delta^{-6}(1+m)^{-1/2}\lesssim (1+m)^{-1/4}.
$$
结合 $r/R\le 2^{-m}$ 就得到 (5)。在 $y=R e_1$ 时对 $Q=2y$ 及 $Q=\theta(u+v)$ 各用一次，结合 (1) 第一行，得到所需反射平方估计。共轭给出负二荷结论。
