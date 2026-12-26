# 任意局部读数压到一粒子壳后的统一光滑性

**条件定理，研究推导待复核。** 使用[低频流交换子](compton.md)的三个输入，取其中的整个荷 $b$ 扇区的简单孤立壳，及流在每份理论上保持荷。以 $\mathcal P$ 表该壳的投影。以下在放大的单位中讨论，壳质量恒为一。单极留数可任意小。

令 $B$ 为固定有界双锥中的中性局部流读数。可取以下两类。

* 范数至多一的局部流代数元素。要求它在该锥的类空补与实时间单极、流的局部读数交换，闭单极用图交织。对实际流酉群生成的代数由[实时间域的局域性](../lattice/spacelike.md#结论)取得。
* 固定个数的紧支光滑流涂抹的乘积及其线性组合，测试在固定有界集内变化，按共同能量域读。在本类取[静态压强](../mass/static-charge.md#一份无点源读数)，故由法向一阶能量界和固定实推动，所有分量均有实时间[逐带一阶估计](../insertion/strong.md#从板读出实时间算子)。实际未放大时可先取与单极共同域相容的 Gevrey 测试，最后对纯流词用光滑近似。

## 结论

在 $\mathscr K=L^2(d^2\mathbf p)$ 的壳坐标内，记 $\omega(B)=(\Omega,B\Omega)$。则
$$
            \mathcal P B\mathcal P
                   =\omega(B)I+K_B(\mathbf p,\mathbf q).
\tag{1}
$$
$K_B$ 在每个紧动量盒有所有阶的一致光滑界，常数可依赖盒和双锥。第一类常数与具体算子无关。第二类常数只需共同能量界、固定词长和测试的相应有限阶半范数。特别地，在两个固定的紧能量带之间，余核在迹范数中相对紧。对任一固定光滑紧动量波包 $\psi$ 及所有上述局部读数，
$$
     |(\psi,\alpha_{(0,x)}(B)\psi)-\omega(B)\|\psi\|^2|
                         \le C_{\psi,N}(1+|x|)^{-N}
                                    \qquad (N\ge1).
\tag{2}
$$
在第一类，这给固定大小的远区域上态的范数差。未给整个无界类空补上的范数差。

## 由低频矩取得离对角的导数

在任意固定紧平面动量盒内先选输出、输入两枚小球，允许中心不同，投影记为 $P_1,P_2$。读
$$
                  P_1 [j^0(X),B] P_2 .
$$
它支在 $|\mathbf x|\le|t|+C$。第一类用 $j^0(X)$ 单独涂抹后与有限带向量配对即可定义交换子，所需一致温和界只用 $\|B\|\le1$ 及点带界。第二类用固定词的能量估计。$B$ 保持荷，故当 $|\mathbf k|$ 充分小，在足够小时间频率窗内只有单位壳作为中间谱。这里中间动量分别是 $\mathbf p+\mathbf k$ 和 $\mathbf q-\mathbf k$，在两端任意固定紧盒中，质量 $1+\gamma$ 与一的能量差都有共同正下界。可取同一窗覆盖两个球及它们的稍大邻域。按[两矩解析性](compton.md#低频矩在空间动量上一致解析)和同样相减，得到在小 $\mathbf k$ 上所有导数算子范数一致有界的核
$$
   D(\mathbf k;\mathbf p,\mathbf q)=
      (\Delta_{\mathbf k} E(\mathbf s)-\Delta_{\mathbf k} E(\mathbf q))
                     K(\mathbf p,\mathbf s)\,B(\mathbf s,\mathbf q),
       \qquad \mathbf s=\mathbf p+\mathbf k,
\tag{3}
$$
其中 $\Delta_{\mathbf k}E(\mathbf s)=E_{\mathbf s}-E_{\mathbf s-\mathbf k}$，$K$ 是[单流的壳核](compton.md#消去一个排序)，$B(\mathbf s,\mathbf q)$ 先为整个壳压缩的分布核。(3) 可先对 $\mathbf k$ 同时涂抹，用两份谱投影读出。右边在实 $\mathbf k$ 上作为分布光滑，因只是对一个分布平移及乘光滑函数，遂有逐 $\mathbf k$ 的等式。

定义 $D_i^B(\mathbf s,\mathbf q)=(s_i-q_i)B(\mathbf s,\mathbf q)$，$i=1,2$。在 (3) 中把能量差写成沿 $\mathbf q$ 到 $\mathbf s$ 线段的梯度积分，得
$$
     D(\mathbf k;\mathbf p,\mathbf q)=
           \sum_{i=1}^2 c_i(\mathbf k,\mathbf s,\mathbf q)
                              D_i^B(\mathbf s,\mathbf q),
$$
$$
 c_i=K(\mathbf s-\mathbf k,\mathbf s)
    \int_0^1\partial_i\Delta_{\mathbf k} E
                           (\mathbf q+t(\mathbf s-\mathbf q))\,dt.
\tag{4}
$$
在 $\mathbf k=h e_j$ 的两份系数行组成的矩阵一致可逆，固定 $h>0$ 足够小。因为除以 $h$ 后积分部分趋向沿线段平均的 $\nabla^2 E$，在指定紧盒内严格正定。$K(\mathbf s,\mathbf s)=b/(2\pi)^2$，其在对角附近有统一光滑界，见[弹性估计 (3)](compton.md#输入和结论)。故矩阵及其逆有一致的所有阶导数界。取球稍大，使 $\mathbf s-h e_j$ 在先前读数内，必要时再缩目标球。

现证明 $\partial_{\mathbf s}^\ell D_i^B$ 在紧片间均有一致算子范数。零阶显然。对 (4) 的 $\mathbf k$ 求 $\ell$ 阶导数，保持 $\mathbf p,\mathbf q$ 固定。最高阶仅有
$$
                  \sum_i c_i(\mathbf k,\mathbf s,\mathbf q)
                      \partial_{\mathbf s}^\ell D_i^B(\mathbf s,\mathbf q).
$$
所有其它项由归纳给出算子界。此处在一个紧片上用光滑函数乘分布核是有界的操作，确实稍扩大后光滑截断，按两个平面变量作绝对可和的 Fourier 级数，每项只在两端各乘一枚相位。$\mathbf k=h e_j$ 处再各自把输出平移回 $\mathbf s$，解出两份最高阶项，得到所求界。归纳可以每阶都先在任意固定紧盒证明，有限次扩盒不需保留同一 $h$。对 $B^*$ 做同一论证给全部纯 $\mathbf q$ 导数界。

乘两端紧片平顶窗以后，分布核的双 Fourier 系数对任意 $l$ 都有
$$
           |\widehat D_i^B(a,c)|
                \le C_l \min((1+|a|)^{-l},(1+|c|)^{-l}) .
$$
确实在对应一侧分部积分后，用算子界对两端二阶范数固定的相位配对。故 $D_i^B$ 是有一致所有阶导数界的普通光滑函数。

## 余下的对角分布

两份函数满足 $(s_1-q_1)D_2^B=(s_2-q_2)D_1^B$。于是 $D_1^B$ 在 $s_1=q_1$ 为零，先在 $s_2\ne q_2$ 读再用连续性。沿第一坐标积分一次导数，得光滑核 $K_B$，使 $D_i^B=(s_i-q_i)K_B$，且全部光滑界一致。余下的分布为对角乘子，因为乘任何一个 $s_i-q_i$ 都为零。这也可以用两端光滑乘子交织及谱定理直接读出。

确定这个乘子只在每个固定理论内进行，无须一致速度。用[孤立壳的局部制备](../lattice/detector.md#第一个能窗中的局部制备)，在足够小的壳片制备紧能量转移的单极 $X$，使 $X\Omega$ 恰落在指定壳上，波函数在该片内光滑非零。还要 $(D-D)\cap\operatorname{spec}_{\mathcal H_0}=\{0\}$，$D$ 为该制备的转移支撑，取片够小即可。任意两个空间平移均有 $X(x)^*X(y)\Omega$ 为真空的倍数。因此
$$
 (X(x)\Omega,(B-\omega(B))X(y)\Omega)
       =(\Omega,[X(x)^*,B]X(y)\Omega)
       =(\Omega,X(x)^*[B,X(y)]\Omega).
$$
如[两个位置分别快降](../lattice/detector.md#两个位置分别快降)，在第一式只截断 $X(x)$ 的 Schwartz 平移，在第二式只截断 $X(y)$。类空交织使两份读数分别对 $x,y$ 任意幂下降，另一个变量一致。第一类 $B$ 不需保持能量域，形式内积中把未截断的 $X$ 留在有限带向量的一侧，截断局部场用其图交织。第二类在共同域上作此运算。空间 Fourier 反演并在片内去掉两份光滑非零制备，得 $B-\omega(B)$ 的压缩在该对角片有普通光滑核，故上述对角乘子必恰为 $\omega(B)$。各片覆盖整个对角，证明 (1)。

最后由绝对可和的双 Fourier 系数及其一致尾得到迹范数相对紧。在空间平移中只增加相位 $e^{i(\mathbf q-\mathbf p)\cdot x}$，按一端动量分部积分证明 (2)。该论证给任意固定大小的局部流测试，无需把单极插入的振幅统一放大到有界。
