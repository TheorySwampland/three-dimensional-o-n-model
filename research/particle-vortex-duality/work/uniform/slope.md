# Villain 的唯一逆质量与平方质量的连续模

**研究推导，待复核。** 沿[冻结端的自由磁化率阈值](threshold.md)记号。下面把[余弦 XY 的质量微分](../mass/inversion.md)迁到严格冻结的 Villain。逐边下界在余弦串上求和，逐边上界则要先删整条链，避免两种常数随串长失控。

## 结论

取 $0<c<c_\chi$，$M=M(c)$。令
$$
    H_n=\sum_{x\in\Pi_n}G_c(x),\qquad
    A(c)=\lim_{n\to\infty}e^{Mn}H_n,
       \qquad \Pi_n=\{x:x_2=n\}.
$$
对每个 $0<c_0<c_\chi$ 存在 $a,C>0$，使得在 $c_0\le c<c_\chi$，
$$
  1\le A(c)\le \chi(c)\tanh(M/2)\le C/M,
   \qquad
  a M^2 A(c)\le -M'(c)\le C A(c)
                   \quad\text{几乎处处}.                            \tag{1}
$$
$M$ 在开区间内局部双 Lipschitz，在 $(0,c_\chi]$ 上严格递减，值域 $[0,\infty)$。$M^2$ 在 $[c_0,\infty)$ 上 Lipschitz，约定在 $c_\chi$ 以后取零。尤其对任意 $\delta\ge0$，
$$
              0\le M(c)^2-M(c+\delta)^2\le C\delta
                         \qquad(c\ge c_0).                        \tag{2}
$$

## 整层原子

有限自由图上把每边换为 $N$ 条强度 $Nc$ 的串联余弦，内部点不共用。对隔开两个原顶点 $u,v$ 的原顶点集 $S$，串联图中每条连接仍必经 $S$。[双流一访](../../../ising-to-o-n/work/switch/background.md#定理)给
$$
       G(u,v)\le\sum_{x\in S} G(u,x)G(x,v),
       \qquad G(u,x)G(x,v)\le G(u,v).
                                                               \tag{3}
$$
第二式只需任意一点 $x$，无需截面。由[串联收敛](../lattice/villain.md#从余弦串联传递配对)两式传给原图 Villain。取逐层截面后按[整层谱的原子](../mass/inversion.md#整层谱的原子)求和，$H_{j+k}\le H_j H_k$，且 $H_n$ 是 $[0,e^{-M}]$ 上正谱的矩。因此 $e^{-M n}\le H_n\le H_0e^{-M n}$，$e^{M n}H_n\downarrow A\ge1$，随后 $A\le\chi\tanh(M/2)$。

以 $F(t)=\widehat G_c(te_2)$，正谱给
$$
 F(t)=\int_{[0,e^{-M}]}\frac{1-s^2}{(1-s)^2+2s(1-\cos t)}\,d\nu(s).
$$
于是 $F(0)\le C F(\min\{M,1\})$，因为 $2s(1-\cos t)/(1-s)^2$ 在所用积分范围有界。按[可和区的滑动红外界](../../../ising-to-o-n/work/infrared/scale.md#fejér-核与滑动红外界)后者至多 $C(1+M^{-2})$，所需反射性见[冻结端](threshold.md#直接以整数穿面系数截断)。在 $c\ge c_0$ 有 $M\le1/(2c_0)$，得 (1) 的第一行界。

## 一条边的上下导数

有限连通图中，取 $u,v$ 两个顶点和一条边 $e=ij$，只改该边的 $c$，其他边为正。记
$$
  P=G(u,i)G(v,j),\qquad Q=G(u,j)G(v,i).
$$
当单边参数在 $[c_0,c_\chi]$ 时，有一致常数
$$
       a\frac{(P-Q)^2}{P+Q}
              \le \partial_{c_e} G(u,v)\le C(P+Q).
                                                               \tag{4}
$$

**下界。** 在串联图上记 $x_0=i,\ldots,x_N=j$ 为该串顶点，$U_k=G(u,x_k),W_k=G(v,x_k)$ 均指串联余弦图。沿所选串有
$$
     G(x_0,x_k)\ge \left(I_1(Nc_e)/I_0(Nc_e)\right)^N\ge d>0.
$$
最后一步由单键大参数的高斯极限在正紧段上一致成立，小 $N$ 另取最小值。由 (3) 得 $U_k\asymp U_0$，$W_k\asymp W_0$。令 $P_k=U_k W_{k+1},Q_k=U_{k+1}W_k$。用[余弦单边四腿下界 (3)](../mass/inversion.md#温度导数的两侧)，链式法则给
$$
    \partial_{c_e}G(u,v)
          \ge N\sum_{k=0}^{N-1}
                      \frac{(P_k-Q_k)^2}{2(P_k+Q_k)} .
$$
由于
$$
    \sum_{k=0}^{N-1}\frac{P_k-Q_k}{W_k W_{k+1}}
         =\frac{U_0}{W_0}-\frac{U_N}{W_N},
$$
Cauchy–Schwarz 和上述可比性给 (4) 下界，右侧 $P,Q$ 用该串的两个端点。先对 $c_e$ 的任一子区间积分，再以有界收敛送全部串长至无穷。有限图 Villain 的导数连续，故得逐点下界。

**上界。** 删除 $e$，记余图角色为 $C_-(q)$，$q=u-v$，$p=i-j$，原图角色为 $C(q)$。$a_k=e^{-k^2/(2c_e)}$，加边的配分比 $D=\sum_k a_k C_-(kp)\ge1$。增边单调和 $a_k'\ge0$ 给
$$
\begin{aligned}
 \partial_{c_e} C(q)
   &=D^{-1}\sum_k a_k'\big(C_-(q+kp)-C(q)C_-(kp)\big)\\
   &\le D^{-1}\sum_k a_k'
            \big(C_-(q+kp)-C_-(q)C_-(kp)\big).
\end{aligned}
$$
在余图使用由串联传来的[跨组 Wick 配对](../../../ising-to-o-n/work/os/cluster.md#结论)。对每一项两组分别为两个端点 $u,v$ 和 $2|k|$ 个重复的 $i,j$。将复坐标展开，每一份发生跨组的配对必把 $u,v$ 都连到 $i,j$。其余腿只用一界，因此括号的绝对值至多
$$
      C^{1+|k|}(2+2|k|)!\,
         (G(u,i)+G(u,j))(G(v,i)+G(v,j)).
$$
已用增边恢复整图。由 (3) 及 $G(i,j)\ge a_1$，最后两个括号的乘积至多 $C(P+Q)$。由于 $a'_k=k^2 a_k/(2c_e^2)$，即使含阶乘也可在参数紧段上一致求和。得证。

## 先积分再取轴向率

把所有边同时取 $c$。在 $(0,c_\chi)$ 的任一紧子区间，(4) 的右端可由区间右端的可和二点卷积控制。有限图先对参数积分，再送体积并对 $v\in\Pi_n$ 求和。用平移把层间的边求和换成对固定的边、两端点在各层求和。下界只留法向边，用 Cauchy–Schwarz 合并分母。于是 $H_n$ 局部绝对连续，且几乎处处
$$
\begin{split}
 a\sum_{t=0}^{n-1}
  \frac{(H_tH_{n-t-1}-H_{t+1}H_{n-t})^2}
       {H_tH_{n-t-1}+H_{t+1}H_{n-t}}
   &\le H'_n\\
   &\le C\sum_{t\in\mathbb Z}H_t
                  (4H_{n-t}+H_{n-t-1}+H_{n-t+1}).
\end{split}
$$
按[整层质量微分的积分步骤](../mass/inversion.md#先积分再取指数率)，除以 $nH_n$ 后在任一参数子区间积分。$e^{-|t|M}\le H_t\le H_0 e^{-|t|M}$，故两端式在各紧子区间有统一支配，$t$ 在区间 $[0,n]$ 外的项归一后消失。中段 $e^{|t|M}H_t\to A$，左右界趋于
$$
       a A\frac{(e^M-e^{-M})^2}{e^M+e^{-M}},
               \qquad C A(4+e^M+e^{-M}).
$$
所夹积分趋于子区间左端 $M$ 减去右端 $M$。这给局部双 Lipschitz 与 (1) 第二组界。由 $M A\le C$ 先在任一紧子区间积分 $|(M^2)'|\le C$，再用[端点连续性](threshold.md#结论)即得 (2)。
