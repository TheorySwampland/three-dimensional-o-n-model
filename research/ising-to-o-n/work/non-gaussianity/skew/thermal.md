# 缩窗单轴平方的条件涨落恰好读出余向量

**研究推导，待复核。** 采用[缩窗的实向量场](../radiallaw/vector.md)的全部模型和极限，固定有限整数 $N\ge3$。特别 $r\ll s$ 为可积二荷牛顿纪录，$s g_s/(r g_r)\to1$，不要求 $\tau/\theta=c_s/c_r$ 有正下界。这里 $\tau=b_s/b_r$。用格点磁轴 $X_i=\sqrt2 s_i^1$，极限牛顿场仍写 $X$，其余坐标用 $Y,Z,\ldots$。记 $\mathcal A$ 为全部格点所有实轴的绝对值，取
$$
        A_X(v)=\frac1\tau\int v(x)X_{p_{r,x}}^2\,dx,\quad
        B_X(v)=\mathbb E[A_X(v)\mid\mathcal A],\quad
        C_X(v)=A_X(v)-B_X(v).
$$
$v$ 为光滑紧支测试。先给定 $\mathcal A$ 再在各轴的 Ising 模型上独立作 FK，记全体开边和绝对值为 $\mathcal G$。

## 结论

沿[余向量场 (1)](../radiallaw/vector.md)的共同极限，设 $Q$ 的磁系数为 $b$，$V_X$ 为余向量 $X$ 坐标，其协方差为 $H$。则
$$
 \boxed{\begin{aligned}
   C_X(v)&\longrightarrow 2(X V_X)(v),\\
   B_X(v)-B_Y(v)&\longrightarrow b\int v({:X^2:}-{:Y^2:}),\\
   \|\mathbb E[C_X(v)\mid\mathcal G]\|_2&\longrightarrow0 .
 \end{aligned}}                                                     \tag{1}
$$
前两行按联合极限及二阶矩理解，也可用下文的共用格点逼近。特别
$$
 \boxed{\displaystyle
      \lim\ \mathbb E\operatorname{Cov}\big(A_X(v),A_X(w)\mid\mathcal A\big)
              =4\iint v(x)G(x-y) H(x-y)w(y)\,dx\,dy .}              \tag{2}
$$
把 $\mathcal A$ 换成 $\mathcal G$ 右侧不变。于是给定绝对值时，Ising 的缩窗平方余项若在一步 Swendsen–Wang 重抽后仍能保留任意固定正比例的相关，便会迫使 $H=0$。更准确地，只要能对某个非零非负紧支窗 $v$ 及 $c>0$ 得到
$$
  \mathbb E\big[\mathbb E[C_X(v)\mid\mathcal G]^2\big]
           \ge c\,\mathbb E C_X(v)^2-o(1),
$$
就有对应的 (2) 右侧为零。这是充分条件，本页不假定其成立。

## 先取掉条件的常数项

$A_X-A_Y$ 是真实的缩窗无迹二次式。由[两个缩窗的极限](../radiallaw/vector.md#恢复矩阵本身)，
$$
  A_X-A_Y\longrightarrow
      b({:X^2:}-{:Y^2:})+2(X V_X-Y V_Y) .                          \tag{3}
$$
这里及下文分布乘积均按该页的共同二阶平滑极限。$A_X-A_Y$ 由[平均高矩](../radiallaw/patch.md#结论)有全部固定高矩。给定 $\mathcal A$ 各轴符号独立，故
$$
      C_X=(I-\mathbb E[\ \cdot\mid\mathcal A])
                      \mathbb E[A_X-A_Y\mid\mathcal A,\text{$X$ 轴符号}] .
$$
这给 $C_X$ 也有全部固定高矩，即使还未控制中心化的 $A_X$ 本身。$B_X-B_Y$ 的高矩亦有界。由[连续振幅恢复](../thickness/recovery.md#局部平方)，(3) 的磁平方差可用 $\mathcal A$ 可测量在二阶逼近。

下面证明 $X V_X$ 有内层只额外读 $X$ 符号的格点逼近，且在给定 $\mathcal G$ 后连常数项也消失。对另一个实轴按相同方法构造。则 (3) 的格点二阶逼近先投影到 $\mathcal A$，再投影到 $\mathcal A$ 与本轴符号，分别给 (1) 第二、第一行。再投到 $\mathcal G$ 给第三行。用[余场的条件二阶式](../radiallaw/vector.md#磁条件矩)即得 (2)。

## 保留本轴符号

先固定非负光滑紧支 $h$。用[筛选式 (5)](../radiallaw/dust.md#一份只读磁平方的筛选)，
$$
 V_X(h)=\lim_n\int h(x)(1-S_n^X(x))^2 U_X(x)\,dx,
 \qquad U_X=b X+V_X ,
$$
其中 $S_n^X$ 是 $n$ 个足够分离的小壳磁 Wick 平方的平均，具体归一见所引页 (3)。该二阶逼近在另乘任一固定磁窗 $X(f)$ 后仍成立。确实至多两份 $U_X$ 的计算可用[独立参考高斯余场](../radiallaw/vector.md#恢复矩阵本身)，其中误差为有界次数的高斯多项式，二阶趋零即在任意固定阶趋零。

把筛选窗由[振幅的局部平方](../thickness/recovery.md#局部平方)换成仅用 $X$ 轴平方半径及其补块总和的读数。在每一固定平滑宽度可用有界连续柱函数逼近，并保持 $(1-S_n^X)^2$ 的非负性。固定 $n$ 时也可对位置积分先作有限分割，用平滑测试的连续性，参见[保留格点符号](../radiallaw/dust.md#保留格点符号)。再用第三轴 $Z$ 把 $U_X$ 换成
$$
       \frac\epsilon{C_\eta}
           \int h(x)Q_s^{XZ}(x) Z_s(\eta_{\epsilon,x})\,dx .
$$
上式使用时将非负筛选因子放入积分。先在固定 $\epsilon$ 作格距极限，再令 $\epsilon\downarrow0$，最后送分割和筛选的精度到极限。由[余向量收缩 (2)](../radiallaw/vector.md#余项的收缩)，这种二阶逼近也可另乘 $X(f)$。用另一根异轴 $Y$ 代替 $Z$ 也一样。固定所有宽度的格点读数有一致高矩，故上述固定误差均可由联合收敛及高矩传递。

现在在格点以 $\mathcal A$ 及 $X$ 轴符号作条件平均。由于用 $Z$ 的表达与用 $Y$ 的表达在给定这些资料后条件独立，两者的二阶差控制各自的条件方差。故条件平均前后的误差趋零，包括另乘 $X(f)$ 时。条件平均后得到
$$
                         W_X(h)=\sum_i l_i X_i,\qquad l_i\ge0,
                 \qquad l_i\text{ 只读 }\mathcal A .                 \tag{4}
$$
权的非负性由两根 $Z$ 腿的非负窗和条件 Ising 二点非负性给出。本段只在每个测试独立固定后选权，不要求同一份权对所有测试线性。

## 只留下两个不同块的符号项

给定 $\mathcal G$ 后，在 (4) 乘 $X_s(f)$，取 $f\ge0$。两份线性式在每个 $X$ 轴 FK 块上都有非负系数，故
$$
               \mathbb E[W_X(h) X_s(f)\mid\mathcal G]\ge0 .
$$
其总均值趋于 $\mathbb E[V_X(h)X(f)]=0$。该条件平均的二阶范数也趋零。为说明尾部，沿联合极限取使各次逼近误差趋零的对角列，则 $W_X(h) X_s(f)$ 的分布及二阶矩均趋于 $V_X(h)X(f)$ 的分布及二阶矩。确实任一固定精度的原格点表达有全部固定高矩和相应的联合极限，再用上述二阶误差即可。故平方一致可积，取条件平均仍保留此性质。结合非负性及均值趋零得到二阶范数结论。

因此任一 $X(f)V_X(h)$ 都可用本轴符号及 $\mathcal A$ 逼近，且给定 $\mathcal G$ 的均值趋零。带号窗拆成非负窗之差。用两个磁窗的有限和逼近平滑乘积，再去平滑，得到 $X V_X$ 的同一结论。以上每一步只涉及至多两份余向量的极限矩。

## 三、四分量的标量部分

若 $N=3,4$，还可将 $A_X(v)$ 本身减去无条件均值，得到一致二阶矩界。对非负 $v$，将 $X,Y$ 放在两个不同的至多二维块。由[振幅格条件](../../os/vector/cluster.md#振幅单调差与正链权)及给定两块长度后的条件独立，有
$$
     \operatorname{Cov}(A_X(v),A_Y(v))\le0,\qquad
         \operatorname{Var}A_X(v)\le\tfrac12
                       \operatorname{Var}(A_X(v)-A_Y(v)).
$$
带号窗可拆分。因而对 $v,f,h$ 非负和 (4) 的同一取限次序，
$$
 \lim\mathbb E\!\left[
   W_X(h)X_s(f)\sum_a(A_a(v)-\mathbb E A_a(v))\right]
                 =2\int v(x)(G*f)(x)(H*h)(x)\,dx .                 \tag{5}
$$
这里各轴的条件均值项都由给定 $\mathcal A$ 的二阶消失舍去，不同轴的 $C_a$ 由条件独立舍去。仅剩本轴 $C_X$，由 (1) 得到右侧。故若 $H$ 非零，标量部分必须保留这一项。
