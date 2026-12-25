# 正交两端的径向响应和虚轴极点

**研究推导，待复核。** 本页从球面锥源定理出发，将普通自由柱的正交端场交比写为一列有符号极点的贡献。角代价给出每个极点上绝对权的共同上界。极点向原点移动才能给正的混合增压，现有估计仍容许沿两个场方向各自累积一个对数。

## 三个变量

取任意有限零场铁磁单位球面图，两个不交的非空端点集 $L,R$，用 $X_L,X_R,Y_R$ 表示两个正交自旋坐标在相应端点集上的和。定义
$$
       Z(t,x,s)=\mu e^{t X_L+x X_R+s Y_R},\qquad
       Z_\perp(t,s)=Z(t,0,s).
$$
固定 $s>0$。对 $t>0$，置
$$
       A(t,s)=s\partial_x\log Z(t,0,s),\qquad
       D(t,s)=s\partial_s\log Z_\perp(t,s).
$$
$A$ 是将两端场夹角从正交向对齐减小时的对数配分导数。$D(t,s)-D(0,s)$ 是正交两端的交比对 $\log s$ 的导数。

记 $\mathrm i a$ 为 $Z_\perp(\cdot,s)$ 在正虚轴上的所有不同零点，$a>0$。存在实数 $\Gamma_a,\Lambda_a$，使
$$
 \boxed{\begin{aligned}
     A(t,s)&=\sum_{a>0}\frac{2t\Gamma_a}{t^2+a^2},\\
     D(t,s)-D(0,s)&=-\sum_{a>0}\frac{2t^2\Lambda_a}{a(t^2+a^2)},
               \qquad |\Lambda_a|\le\Gamma_a .
 \end{aligned}}                                                    \tag{1}
$$
在简单根处 $\Lambda_a=s\, da/ds$。若该根为多重根，仍只取一个留数。具体地，令 $\rho(s')$ 为邻近 $s'$ 时，包围 $\mathrm i a$ 的固定小圆内所有根按重数作和，则 $\Lambda_a=-\mathrm i s\rho'(s)$。因为对 $t$ 的对数导数取带 $t$ 因子的围道积分给出 $\rho$，对 $s$ 求导并分部即知 $\rho'(s)$ 是 $-\partial_s\log Z_\perp$ 在该点的留数。

## 半平面内的正实部

由[球面锥源定理](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)，$Z_\perp(t,s)$ 在 $\Re t>0$ 非零，其余各处于锥边界的点可先补小正场，再用 Hurwitz；在实正 $t$ 处它为正。利用 $X$ 的整体反号，$Z_\perp$ 为 $t$ 的偶函数，所有根都在虚轴。进一步有
$$
          \Re \big(A(t,s)\pm\mathrm i D(t,s)\big)\ge0
                         \qquad (\Re t>0).                          \tag{2}
$$
事实上在 $R$ 上用 $x X+(s\pm\mathrm i x)Y$。固定 $t$ 在右半平面，这一方向在锥边界，先改作 $xX+(s\pm\mathrm i(1-\varepsilon)x)Y$，再将锥源定理的多项式逼近取在需用的紧集上。对 $\Re x>0$ 有 $\Re x>|\Im(s\pm\mathrm i(1-\varepsilon)x)|$，故关于 $x$ 的逼近多项式所有根都在闭左半平面。它在 $x=0$ 的对数导数实部非负，因每个根只给出一个实部非负的倒数。最后用 $Z(t,0,s)\ne0$，依次送逼近、补入的场及 $\varepsilon$ 到极限并乘 $s$，得到 (2)。

说明由 (2) 得 (1) 的细节。任意一个 $B=A\pm\mathrm i D$ 在右半平面实部非负，在虚轴除孤立点外取纯虚值，因为 $A$ 为奇、$D$ 为偶且二者在实轴上为实数。若在虚轴有极点，非负实部限制它只能是一阶且留数非负实。应用右半平面的 Herglotz 表示，得到
$$
 B(t)=B(0)+c t+
       \sum_{\omega\ne0} b_\omega
                   \left(\frac1{t-\mathrm i\omega}
                                  -\frac1{-\mathrm i\omega}\right),
 \qquad
 c\ge0,\quad b_\omega\ge0,\quad
             \sum_\omega\frac{b_\omega}{1+\omega^2}<\infty .
$$
这里支撑仅是极点。可直接把非负调和函数 $\Re B$ 拉回单位圆盘，在半径趋一的圆上用 Poisson 积分并取有限正测度的弱极限。跨边界解析且实部为零的开弧上极限测度为零，故只剩离散点和无穷远；各离散点给出的系数恰为留数。再用 $B(0)$ 恢复虚常数。上述差的级数在避开极点的紧集绝对一致收敛。实轴上 $|A|,|D|\le s|R|$，从而 $c=0$。

在 $\mathrm i a$ 处 $A$ 的留数为实数 $\Gamma_a$，$D$ 的留数是 $-\mathrm i\Lambda_a$，在 $-\mathrm i a$ 处分别为 $\Gamma_a,\mathrm i\Lambda_a$，这由奇偶性及共轭性给出。故两种 $B$ 的留数非负等价于 $|\Lambda_a|\le\Gamma_a$，配对即得 (1)。

## 角曲率给出的预算

设 $N\ge4$。取真实场 $t e_X,s(\cos\theta\,e_X+\sin\theta\,e_Y)$，对数配分为 $p(\theta)$。用未受场的第三轴 $W$，记
$$
             T_\theta=t s\langle W_L W_R\rangle_\theta .
$$
整体转动分部给 $p'(\theta)=-\sin\theta\,T_\theta$，并有 $T_{\pi/2}=A(t,s)$。若让两端角度分别变化，混合导数恰为 $-p''(\theta)$。由[余维二协方差支配](../../../ising-to-o-n/work/ising-ii/lorentz.md#任意分量数的协方差支配)，其绝对值至多为 $T_\theta$。故从 $\sin\theta\,T_\theta'\le(1-\cos\theta)T_\theta$ 得到
$$
                       A(t,s)\le 2T_0 .
$$
特别在[两端角曲率的柱](../../../ising-to-o-n/work/center-plane/tilt-cost.md#结论)上，(1) 第一行在每个 $t,s$ 处均有上界 $2Sb_n/n$，其中 $S$ 为截面积、$n$ 为两端距离，$b_n$ 为该文第二节所取的趋零量。

对 (1) 求导，还有
$$
 \begin{aligned}
      |\partial_{\log t}D(t,s)|
        &\le\sum_{a>0}\frac{4a t^2\Gamma_a}{(t^2+a^2)^2}
                   \le A(t,s),\\
      \int_0^\infty |\partial_{\log t}D(t,s)|\,\frac{dt}{t}
        &\le \frac2\pi\int_0^\infty A(t,s)\,\frac{dt}{t}.
 \end{aligned}                                                      \tag{3}
$$
后者逐项积分，允许右侧无穷。更直接的充分条件是使
$$
      \int_0^\infty\sum_{a>0}\frac{(-\Lambda_a(s))_+}{a}
                                      \frac{ds}{s}=o(n\log n)
$$
对相应的一组柱成立，此时正交场交比的上界为该量的两倍。此处只给上界；对要应用[自由端四个图](../../../ising-to-o-n/work/ising-ii/center.md#两面加场和自由端的交比)的带负号项还需另作下界。不能只从 (2) 推出每根都远离原点。


## 只用两根对称柱

对固定中心收敛，可以完全去掉刚才提及的负号项。假设 $N\ge5$，方形横截面为 $[-L,L]^2$。取 $k=\lfloor L/5\rfloor$，$j_1=2k$ 和 $j_2=3k$。对第一个长度的柱，两端各接同样的无限长自由延伸，对第二个长度同时取自由端。无限长延伸可理解为先在有限图上计算再取上极限。定义
$$
          I(j)=\int_0^\infty \sum_{a>0}
                            \frac{(-\Lambda_a(s))_+}{a}\frac{ds}{s}.
$$
若两种柱满足 $I(j_1)+I(j_2)=o(L\log L)$，则零磁化时普通自由居中立方盒固定中心收敛到唯一平移不变 Gibbs 态。这里每种对称柱都只使用极点向原点移动的部分。

确实，对两个相同的端向量 $f=\Omega$ 或 $b$，从端场零到无穷的归一重叠代价 $M_j(f,\delta_{e_X})$ 恰为
$$
      \lim_{t\to\infty}
        \log\frac{Z(t,t,0)Z(0,0,0)}{Z(t,0,0)Z(0,t,0)} .
$$
这里 $Z(t,t,0)$ 取两端同向，$\delta_{e_X}$ 按集中到同一张全对齐端面的意义使用。将分子改成正交场时，(1) 的第二式从零到 $t$ 积分给出 $2I(j)$ 的上界。由[转到直角的代价](../../../ising-to-o-n/work/os/vector/angle.md#任意分量数的角度界)及 $T_0\le \beta S/j$，转回对齐至多另付 $C S/j$。这些界对相同长度的两侧延伸一致成立。

在[移动切口 (4)](../../../ising-to-o-n/work/longitudinal-zero/symmetric.md#移动切口)中只走两步，依次取 $\Omega,\delta_{e_X},b$，用 $j_*=k$ 和上述两个长度。因此
$$
              k d_L\le 2 I(j_1)+2 I(j_2)+C S/k ,
$$
其中 $d_L=\log\|T\|-(P_{L+1}-P_L)$，$P_j$ 为自由柱对数配分。上述条件给 $d_L=o(\log L)$，故[半整数采样](../../../ising-to-o-n/work/ising-ii/prism/sampling.md)适用。对有限延伸的极点和不需取任何逐根极限。
