# Q1　由零频和全交错频率控制全部动量

取边长 $L$ 为四的倍数的周期立方体，无场、最近邻、单位球面、各边同强度 $\beta>0$。写
$$
  S_L(k)=\frac1V\left\langle\left|\sum_x e^{\mathrm i k\cdot x}s_x
                             \right|^2\right\rangle,\qquad
  x_j=2-2\cos k_j,\quad \lambda=\sum_{j=1}^3 x_j,\quad
  \boldsymbol\pi=(\pi,\pi,\pi).
$$
以下有限体积不等式与分量数无关。应用于 Q1 时用 $N\ge3$。

## 一　两个端点给出一条直线

对每个格上频率，
$$
 \boxed{\qquad
   \frac1{S_L(k)}
       \ge \frac{1-\lambda/12}{S_L(0)}
                  +\frac{\lambda/12}{S_L(\boldsymbol\pi)} .
       \qquad}                                                      \tag{1}
$$
特别 $\lambda S_L(k)$ 的最大值在全交错频率达到。证明用到两种切片。只在三个坐标方向分别做插值时，还会剩下一个或两个 $\pi$ 的混合角点。

**坐标切片。** 把一个方向当时间，层内权各分一半给相邻转移。实对称转移算子 $T$ 的核是两侧层内半权乘 $\exp(\beta\sum_x s_x\cdot s'_x)$。幂展开给半正定，有限层紧空间上为 Hilbert–Schmidt 算子。固定层内频率，一个自旋分量的归一化层傅里叶和为乘法算子 $B$。第 $j$ 层和第零层的相应二点，由
$$
        \operatorname{Tr}(T^{L-j} B T^j B^*)/\operatorname{Tr}(T^L)
$$
给出，取 $j=0,\ldots,L-1$。对每对谱值 $a,b$，谱展开的权为矩阵元模平方，时间序列为 $a^{L-j}b^j$。再做时间傅里叶和取实部，层内反射使所得亦为实值。对 $a\ne0,\ r=b/a$，在离散时间频率 $v$ 上贡献的核为
$$
    a^L\operatorname{Re}\frac{1-r^L}{1-r e^{\mathrm i v}}
      =\frac{a^L(1-r^L)}2
          \left(1+\frac{1-r^2}{1-2r\cos v+r^2}\right).
$$
单看此式的常数可有负号。将 $B$ 与 $B^*$ 两个相反层内频率平均（由反射二者相同），再交换两个谱指标配对。常数项消去，得到
$$
    \frac{a^L(1-r^L)(1-r^2)}{2(1-2r\cos v+r^2)} .                   \tag{2}
$$
零谱值取连续极限即可。$r=1$ 时为集中于零频的非负项，也可对离散频率取极限。绝对收敛由 $|a|^{L-j}|b|^j\le |a|^L+|b|^L$ 及 $B$ 有界得到。故固定其它两个频率，$S_L$ 为正仿射分母倒数的非负和，变量为 $x=2-2\cos v$。取倒数后关于 $x$ 凹，可由
$$
       \left(\sum_i w_i/l_i\right)^{-1}
         =\inf_{\sum_i \sqrt{w_i}\,z_i=1}\sum_i l_i z_i^2
$$
对有限和证明，再取极限。实自旋全支撑保证 $S_L$ 严格正。这里以及下文的凹性只需在取到的离散值上满足弦不等式。

**对角切片。** 只需一个特殊频率比较。以 $j=x_1+x_2\bmod L$ 编层，固定第三方向频率 $w$，记
$$
        B_j=L^{-1}\sum_{a,b}(-1)^a e^{\mathrm iwb}s_{a,j-a,b},
        \qquad c_j=\langle B_j\cdot\overline B_0\rangle .
$$
交换前两轴得 $c_j=(-1)^j c_j$。对 $j=2h$，关于第 $h$ 层的反射
$(x_1,x_2,x_3)\mapsto(h-x_2,h-x_1,x_3)$
把 $B_0$ 送到 $(-1)^h B_{2h}$。反射固定第 $h$ 和第 $h+L/2$ 层的每个点。给定这两层，其余两半条件独立且互为镜像，因为每步层数至多变化一。因此 $(-1)^h c_{2h}\ge0$，就是对应条件均值的模平方期望（$j=0$ 直接成立）。时间频率取 $-\pi/2$ 时所有偶层项均非负，于是
$$
            S_L(\pi,0,w)\le S_L(\pi/2,-\pi/2,w).                     \tag{3}
$$

**合并。** 令 $F(x_1,x_2,x_3)=1/S_L(k)$，由各轴反射良定义。以 $f_j$ 表示 $j$ 个坐标为四、其余为零的角点值。由 (3) 和分别凹性，
$$
  f_1\ge F(2,2,0)\ge(f_0+2f_1+f_2)/4,\qquad
  f_2\ge F(2,2,4)\ge(f_1+2f_2+f_3)/4 .
$$
故 $f_j\ge f_0+(f_3-f_0)j/3$。将任意动量按各坐标依次在零与四之间作弦插值，等价于各坐标独立以概率 $x_i/4$ 取四，再对角点下界求平均。这就得到 (1)。

## 二　谱缺额不能只堆在最高频

写
$$
  D_L=N-\beta\lambda S_L,\quad d_L=D_L(\boldsymbol\pi),\quad
  \delta_L=\int D_L=N-6\beta(1-u_L),\qquad
  u_L=\langle s_0\cdot s_{e_1}\rangle .
$$
本节积分为所有周期频率的均匀平均。由周期高斯支配及 (1)，
$$
                       D_L(k)\ge d_L\ge0 .
$$
令 $C=\lambda(D_L-d_L)$。它关于每个 $x_i$ 分别凹。确实 (2) 中的每项乘 $\lambda^2$ 后均为仿射函数平方除以正仿射函数，故分别凸。乘以 $-\beta$ 再加线性项即得。若某坐标为零，$C$ 仍非负。因此在所有 $x_i>0$ 的格点，
$$
                      R=C/(x_1x_2x_3)
$$
逐坐标不增，原因是非负凹函数除以自变量在正半轴不增。

以 $x_1x_2x_3/\lambda$ 乘权归一化，则 $R$ 与 $1/\lambda$ 的协方差非负。可用
$1/\lambda=\int_0^\infty e^{-v\lambda}dv$ 将该律写成独立坐标律的混合。每个分量中两个递减函数正关联，可逐坐标使用一维协方差不等式。随 $v$ 增大各坐标随机减小，两个条件均值均递增，故混合后仍成立。于是
$$
  \int_{\prod x_i>0}\frac{D_L-d_L}{\lambda}
     \ge c_L\int_{\prod x_i>0}(D_L-d_L),\qquad
     c_L=\frac{\int x_1x_2x_3/\lambda^2}{\int x_1x_2x_3/\lambda}.      \tag{4}
$$
原点处两个被积函数取零。平面 $\prod x_i=0$ 的质量至多 $3/L$，右侧省略的 $D_L-d_L$ 积分至多 $3N/L$，左侧非零频率被省略的项均非负。

## 三　缩小重入窗口

以下 $G_0=\int 1/\lambda$ 和
$$
     c_*=\frac{\int x_1x_2x_3/\lambda^2}{\int x_1x_2x_3/\lambda}
$$
都用连续 Haar 积分。$c_L\to c_*$。有
$$
                       1/9<c_*<G_0 .
$$
事实上在按 $x_1x_2x_3$ 加权的独立坐标律下 $\lambda$ 均值为九，故由严格 Jensen 再用二阶矩不小于均值平方，得第一式。第二式可在原 Haar 乘积律下直接比较，$x_1x_2x_3/\lambda$ 逐坐标严格递增（其余正时），$1/\lambda$ 递减，故二者严格负关联。

记 $\delta=N-6\beta(1-u)$，$u$ 是周期极限的最近邻点积，$d_\pi=\limsup_{4\mid L\to\infty} d_L$。则
$$
 \boxed{\qquad \beta m_*^2\ge
      \beta-NG_0+c_*\,\delta+(G_0-c_*)d_\pi .\qquad}                 \tag{5}
$$
确实有限体积恒有
$$
 \beta\langle|\bar s|^2\rangle=
       \beta-(N-d_L)\int_{k\ne0}\frac1\lambda+
                      \int_{k\ne0}\frac{D_L-d_L}{\lambda}.
$$
用 (4)、三维离散格林值收敛以及[全盒球面极限](loop.md)，取达到上极限的子列即得 (5)。

因此失序点 $b$ 必须满足
$$
      b+c_*\{N-6b(1-u_b)\}+(G_0-c_*)d_\pi(b)\le NG_0 .             \tag{6}
$$
若希望只检验一个随温度严格递增的量，可用
$$
             B(\beta)=\beta+\delta(\beta)/9
                 =N/9+\beta(1+2u_\beta)/3 .
$$
因为 $u_\beta\ge0$ 且随 $\beta$ 不减，$B$ 严格递增。任一满足 $B(\alpha)\ge NG_0$ 的点，右边所有温度均有序。这把[原窗口式 (6)](window.md)的系数 $1/12$ 提升至 $1/9$，且 (5) 保留了额外的交错频率修正。尚未控制 (5) 两侧之间的余量如何随温度变化，因而没有排除更早的有序分支。
