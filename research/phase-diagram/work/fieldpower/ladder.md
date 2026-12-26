# 同向开路的可交换积分与转动的二阶项

研究推导，待复核。在[逐轴开路加权](../neutrality/tilted.md)的有限零场四分量图上，取任意不同点 $x,y$。沿用该页的 $r,\lambda,E,G,H$，记
$$
 X_k=\langle z_x^k\bar z_y^k\mid r\rangle,\qquad
 Y_k=\langle w_x^k\bar w_y^k\mid r\rangle,\qquad X=X_1,\quad Y=Y_1 .
$$
角二点都含端点半径。$X_0=Y_0=1$。$J$ 表示边强的对称矩阵，对角为零。本文的 $\partial_{J_{ij}}X_k$ 在固定半径后只改变第一平面的一条无向边 $ij$，即使这条边原来不存在也可取右导数。对角导数约定为零。

## 二阶项

令 $K=G\odot H$ 为两核的逐项乘积，$k$ 为正整数。对闭立方体上的光滑表函数 $F$ 有
$$
 \boxed{\quad
 E[\nabla X_k^{\mathsf T} K\nabla F]
    = k E[(X_k-k X_{k-1}Y)F]
          +E\sum_{ij} H_{ij}\,(\partial_{J_{ij}} X_k)\,
                                         \partial_{ij}F .
     \quad}                                                        \tag{1}
$$
末项按有序点对求和。系数全部非负，由圆周 Ginibre 直接得到。因此对所有异点混合导数同号的测试，最后的余项同号。特别对平滑凹函数 $\phi$ 和任意 $c_i\ge0$，
$$
 E[\phi'(c\cdot r)\nabla X_k^{\mathsf T} K c]
         \le k E[(X_k-k X_{k-1}Y)\phi(c\cdot r)] .
$$
这个变换把[径向散度 (3)](../neutrality/tilted.md#四个可逆式)的对角项及同号标记部分都消去，只留非对角的角能量协方差。

## 每对端点的积分算子

在第一平面角图固定半径，写 $Z$ 为该角配分。设 $I_i f(r)$ 将 $r_i$ 从零到当前值积分，其余坐标不变。记
$$
      T_{ij}=Z^{-1}\mathcal T_{ij}Z,\qquad
      \mathcal T_{ij}=\sum_{\gamma:i\to j}
                    \prod_{e\in\gamma}(J_e/2)
                    \prod_{v\in\gamma}I_v .
$$
这里 $Z$ 作乘法。对所有有限游走求和，访问计入首尾，重访重复积分，$i=j$ 时包括含一个 $I_i$ 的零步路。对任意游走，各点积分算子交换。按各点访问数 $n_v$，一项的算子范数至多为边因子乘 $\prod_v1/n_v!$，故在每个固定有限图上绝对收敛。所有端点对的 $T_{ij}$ 彼此交换，且 $T_{ij}=T_{ji}$。有
$$
   T_{ij}1=G_{ij},\qquad k! T_{xy}^k1=X_k,\qquad
       k! T_{xy}^{k-1} T_{xi}1
           =R_i^k:=\langle z_x^k\bar z_y^{k-1}\bar z_i\mid r\rangle.
                                                                    \tag{2}
$$
更一般地，等数的正负荷的角矩等于对两组带编号端点的每个双射，将相应的 $T_{ij}$ 相乘再作用到一，最后对双射求和。

确实，按[场腿路径与长度](bridge.md#路径和长度)作实配对。每对收缩只能从正标签到负标签，给因子二。固定收缩的游走后，每次访问扣一份平方长度，积分先验付 $1/2$。每条路的初始二与首访的 $1/2$ 抵消。余下角配分在所有访问扣完后读取。单点原有 $d$ 个普通配对，额外 $n$ 次访问，分母是 $2^{d+n}(d+n)!$。把 $r^d/(2^d d!)$ 作 $n$ 次 $I/2$ 恰得 $r^{d+n}/(2^{d+n}(d+n)!)$。普通边副本由编号后沿配对取走，选择数抵消边阶乘。余下各路在本点只读总次数，故指定路径间的取出次序也可以交换。以上直接给出双射求和及 (2)。

例如给定 $r$，按 $k$ 条第一平面的指定开路取出所有平方长度，剩余第一平面平方长度为 $r^-$。有
$$
 E[X_l(r^-)\mid r,\ k\text{ 条路}]
     =\frac{T_{xy}^k X_l}{T_{xy}^k1}
     =\frac{X_{k+l}}{\binom{k+l}k X_k}.
                                                                    \tag{3}
$$
式中条件只给出条数，游走和扣去的长度都要平均。若 $r$ 先按 $\lambda X_k$ 归一抽取，$r^-$ 的边缘按 $\lambda Y_k$ 归一。确实在 $\lambda$ 下 $T_{ij}$ 的伴随是第二平面同式，因第一平面 $Z$ 约掉后 $I_i$ 的伴随从当前值积到一，正是 $1-r_i$ 的同一积分。

## 任意条路径的可逆式

记
$$
     G^{[k]}_{ij}=\frac{T_{xy}^k G_{ij}}{T_{xy}^k1},
                  \qquad D^k=G-G^{[k]} .
$$
第二平面按同法写 $H^{[l]}$。$G^{[0]}=G$，$0\le G^{[k]}_{ij}\le G_{ij}$ 由给定余下半径后的单调性。对任意非负整数 $k,l$ 定义
$$
 \begin{aligned}
    K^{[k,l]}&=G^{[k]}\odot H^{[l]},\\
    \mathcal L_{k,l}F
     &=\sum_{ij} K^{[k,l]}_{ij}\partial_{ij}F
             +\sum_i(H^{[l]}_{ii}-G^{[k]}_{ii})\,\partial_iF .
 \end{aligned}
$$
则对任意光滑测试 $F,B$ 有
$$
  E[X_kY_l B\mathcal L_{k,l}F]
          =-E[X_kY_l\nabla B^{\mathsf T}K^{[k,l]}\nabla F] .        \tag{4}
$$
在 $k,l\le1$ 时正是[逐轴开路的四个可逆式](../neutrality/tilted.md#四个可逆式)。一般情形，按 (2) 先固定第一平面的 $k$ 条路与第二平面的 $l$ 条路和所有扣去的平方长度。每点两块扣去的总量记为 $a_i,b_i$。剩余坐标满足
$$
             |z_i'|^2=r_i-a_i,\qquad |w_i'|^2=1-r_i-b_i.
$$
由于 $\lambda$ 的无作用先验是均匀的 $dr_i$，固定这些扣量后剩余律仍是四维球面模型，各处半径为 $\sqrt{1-a_i-b_i}$。对余下两平面各一根轴作共同转动，按所引页的方法分部。再回到固定原表 $r$，两组路径由 (2) 在条件下独立，所以两个余核取乘积。此法不需要将实轴的 $k$ 次幂当作球谐。

## 同号项和角导数

写 $T=T_{xy}$。置
$$
     \Theta_{ij}=\frac{k\, k!}{2}
                T^{k-1}(T_{xi}T_{jy}+T_{xj}T_{iy})1 .
$$
有逐项等式
$$
           \Theta_{ij}-X_k D^k_{ij}=\partial_{J_{ij}}X_k .           \tag{5}
$$
对 $i\ne j$，在游走里指定一次经过 $ij$ 的副本，将其切开，有
$$
    \partial_{J_{ij}}\mathcal T_{xy}
       =(\mathcal T_{xi}\mathcal T_{jy}
                               +\mathcal T_{xj}\mathcal T_{iy})/2 .
$$
同一段游走若多次经过就按位置重复计算。对 $k! Z^{-1}\mathcal T_{xy}^k Z$ 的函数值求导，利用可交换性和 $\partial_{J_{ij}}\log Z=G_{ij}$ 即得 (5)。对角可暂加一个势 $s r_i$。原角矩与此势无关，而
$$
         [r_i,\mathcal T_{xy}]=\mathcal T_{xi}\mathcal T_{iy}
$$
由 $[r_i,I_i]=I_i^2$ 在每次访问上求和成立。于是 $X_k D^k_{ii}=k\,k! T^{k-1}T_{xi}T_{iy}1$。这里对角没有无向边的 $1/2$。

## 消去对角项

由 (4) 分别取 $k=l=0,B=X_k$ 和 $l=0,B=1$，相减得
$$
 E[\nabla X_k^{\mathsf T}K\nabla F]
    =E X_k\left[\sum_i D^k_{ii}\partial_iF
                 -\sum_{ij}D^k_{ij}H_{ij}\partial_{ij}F\right].
$$
代入 (5)，只须计算 $\Theta$ 的散度。记 $S_i^k$ 为 $R_i^k$ 交换 $x,y$ 后的读数。则
$$
   \sum_j\partial_j(\lambda \Theta_{ij} H_{ij})
        =\lambda\left[\frac k2(R_i^k H_{iy}+S_i^k H_{ix})
                                      -\Theta_{ii}\right] .         \tag{6}
$$
确实，按游走最后一次到达 $j$ 处的最后一步区分，有算子关系
$$
          \partial_j \mathcal T_{yj}
              =\mathbf1_{\{j=y\}}\operatorname{Id}
                              +\tfrac12\sum_h J_{jh}\mathcal T_{yh}.
$$
用可交换性将 $\mathcal T_{yj}$ 放在最左边。故 $Z\Theta_{ij}$ 的 $\partial_j$ 导数由两处端点项 $k Z(\mathbf1_{\{j=y\}} R_i^k+\mathbf1_{\{j=x\}} S_i^k)/2$ 和 $\sum_h J_{jh} Z\Theta_{ih}/2$ 组成。第二平面 $Z' H_{ij}$ 的相应导数是 $-Z'(\mathbf1_{\{j=i\}}+\sum_h J_{jh}H_{ih}/2)$。逐项相乘求和，两份边项相消，给出 (6)。在 $r_j=0$ 或 $1$ 时乘积通量为零。

因此 $\Theta_{ii}$ 与散度中的末项相消。余下两份一阶项分别应用[共同转动](../neutrality/window.md#两个方向)，即
$$
     E\sum_i R_i^k H_{iy}\partial_iF=E[(X_k-k X_{k-1}Y)F].
$$
对此式可直接转动 $z_x^k\bar z_y^{k-1}\bar w_y$，$z_x$ 有 $k$ 个可选位置。交换两端同样成立。这样得到 (1)。

在[真实前缀的同阶序列](physical.md#同阶序列)上，需处理的两层恰为 $X_2,X_3$。公式 (1) 可直接用于它们，但 $F$ 取一次角核时的混合导数没有在此证明固定符号，故目前不能以一阶转动量代替整个左侧。
