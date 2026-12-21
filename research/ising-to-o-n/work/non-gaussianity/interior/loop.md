# 把二访余项写成闭路对外端的损失

**研究推导，待复核。** 使用[外端的对称余项](symmetric.md)中的三维临界自由 XY。先在任意有限零场铁磁 XY 图证明一个时间公式。它也适用有删边的图。$F_{ij}=G^J_{ij}$，$K^J_{xy}=\langle z_x^2\bar z_y^2\rangle_J$。一条已经读出的路 $\sigma$ 带实际时间，$p_x^2=1-T_x(\sigma)$。写
$$
     F^\sigma_{ij}=p_i p_j G^{pJp}_{ij},\qquad
     K^\sigma_{xy}=p_x^2 p_y^2 K^{pJp}_{xy}.
$$
实际时间按 [单纯形](../../os/vector/suffix.md#时间密度)计算。未标记的普通桥 $\mu_{ij}$ 总质量是 $F_{ij}$。给定外端 $w$ 和终点 $b$，不要求两点相隔。

## 不指定根的正测度

每个有向闭步列 $(v_0,\ldots,v_{k-1},v_k=v_0)$、$k\ge1$，在 $v_i$ 给第 $i$ 步一个出发时间 $s_i>0$，$0\le i<k$。记 $T_x=\sum_{i:v_i=x}s_i\le1$，边权 $J_{uv}/2$。取全部这样有起始编号的步列，积分
$$
      \frac1k \prod_{i<k}\left(\frac{J_{v_i v_{i+1}}}2\,ds_i\right)
                                 \frac{Z(pJp)}{Z(J)} ,
$$
只读不依赖循环移位的函数。另在每个顶点加入只有一次停留、没有边的圈，$T_x=s\in(0,1]$，密度为 $s^{-1}ds\, Z(pJp)/Z(J)$。所得 $\sigma$ 有限正测度记为 $\mathcal L^J$。单点项的无穷质量只在不带时间权时出现，下面不作概率归一。

对只依赖各点时间向量的有界可测 $f$ 有
$$
          \int T_x f\,d\mathcal L^J=\int f\,d\mu_{xx},
        \qquad
          2\int T_x T_y\,d\mathcal L^J= K^J_{xy}\quad(x\ne y).
                                                                    \tag{1}
$$
首先将 $T_x$ 展成各次从 $x$ 出发的停留，移到该次为起点。每个长度 $k$ 的编号闭步列及一次指定访问的旋转求和消掉 $1/k$，即使步列有非平凡周期也按位置求和。将被选停留拆为起、终两次，拆点积分正产生原来的停留长度，得到普通根闭迹的绝对时间密度。单点项同样恰好恢复零步根闭迹。第二式用[根闭迹上的一访 (4)](root.md#同号的两枚根标签)。特别 $\int T_x\,d\mathcal L^J=1$，这也保证了所用测度的 $\sigma$ 有限性。

## 交换披露的次序

令
$$
          d\mathcal D_{wb}(\sigma)=
                    (F_{wb}-F^\sigma_{wb})\,d\mathcal L^J(\sigma).
$$
由 Ginibre 得到正测度。则
$$
 \boxed{\begin{aligned}
   \int T_x\,d\mathcal D_{wb}
                      &=\int T_x\,d\mu_{wb},\\
   2\int T_xT_y\,d\mathcal D_{wb}
                      &=\int(K^J_{xy}-K^\gamma_{xy})\,d\mu_{wb}(\gamma)
                                                &&(x\ne y).
 \end{aligned}}                                                    \tag{2}
$$
第二式表明[二访余项 (2)](symmetric.md#只在删去外链以前恢复纯二荷)的来源可以从删去一根外链改成删去一个圈。第一式给出**同一份**损失测度的一阶边缘，不需要上界代替它。

确实给定 $\sigma$ 后再在当前图上读取 $w\to b$ 的一条普通桥，含两枚端点半径。将桥在每个 $z$ 的各次相对时间乘 $1-T_z(\sigma)$，得到原图实际时间。在每个顶点，边强乘子及端点半径恰好是该点每次停留一份 $1-T_z(\sigma)$，抵消变量替换的 Jacobian。两次配分比相乘只看余下的总时间。故一次给出这两条路时，只需所有实际停留在每点之和不超过一，其余权中没有先后次序。对零步圈 $ds/s$ 在放缩下保持不变，结论也相同。零剩余时间的边界取零测忽略。于是先读桥 $\gamma$ 后读圈时，(1) 的第一、二阶各给 $p_x(\gamma)^2$ 及 $K^\gamma_{xy}/2$。由非负性可以先分别交换再相减，便得 (2)。

特别地，在每个有限图定义
$$
            L^{wb}_{xy}=\int T_x T_y\,d\mathcal D_{wb}
                                      \qquad\text{含 }x=y .
$$
这是由非负向量外积平均得到的完全正矩阵。对角至多为 $\int T_x d\mu_{wb}$，没有使用 $K^J_{xx}=1$ 来补齐它。

## 传递到内区

沿用[对称余项 (1)](symmetric.md)的任意弱外端、未动盒、W、无纯接触子列和普通上纪录。按终点加权时取
$$
        d\mathfrak D_R=\frac{1}{N\bar h}\sum_b
                         \delta_{b/R}\,d\mathcal D_{wb},\qquad
        d\tau=\frac1{N b_R}\sum_x T_x\delta_{x/R},\qquad N=R^3.
$$
终点变量仍记为 $b$。在任意非负紧支连续终点测试 $f$ 下有
$$
 \begin{aligned}
 \lim_R\int f(b)\,\tau(dx)\,d\mathfrak D_R
               &=\int f(b)\lambda(x)G(x-b)\,db\,dx ,\\
 \lim_R\int f(b)\,\tau(dx)\tau(dy)\,d\mathfrak D_R
               &=\tfrac12\int f(b)D_b(x,y)\,db\,dx\,dy .
 \end{aligned}                                                     \tag{3}
$$
按局部弱测度理解。第二行在所有位置的对角也没有额外质量。因此 $D_b$ 给出一个几乎处处定义的局部可积核。对几乎每个 $b$，任取一组连续紧支非负函数 $\phi_i$，都有
$$
          \left(\iint \phi_i(x)\phi_j(y)D_b(x,y)\,dx\,dy\right)_{ij}
                         \ \text{完全正}.                             \tag{4}
$$
这项限制同时看到许多正窗和一个真实终点。

说明第二行去掉对角的细节。第一行由 (2) 和[内区一访 (1)](response.md)已知。取足够大固定格胞 $A$ 包住全部涉及的位置，改图上的外链总时间 $T_A/m_R$ 在相应终点混合下每个固定阶矩有界，见[相对高矩 (2)](../interiorbox/power.md)。若 $x,y$ 分到同一座边长 $d\le R$ 的格盒 $B$，对该盒有
$$
 \int T_B^2\,d\mathcal D_{wb}
     =\int d\mu_{wb}(\gamma)
          \left(\int T_B^2\,d\mathcal L^J
                 -\int T_B^2\,d\mathcal L^{pJp}_{\rm abs}\right).
$$
下标表示把剩余圈的时间换回绝对值。为了控制右侧的差，不能分别用原圈的二次矩上界，因为 $\sum K_{\rm lat}$ 可以有额外振幅。可直接用外链上的上界，证明如下。

由[带符号切口](../branch/cumulant.md#带符号的格点恒等式)得
$$
  4\int T_{x<y}\,d\mu_{wb}
     =\langle\bar z_w z_b z_x^2\bar z_y^2\rangle_J
                              -\int K^\gamma_{xy}\,d\mu_{wb} .
$$
这里 $x\ne y$，$T_{x<y}$ 从 $w$ 起算。与交换 $x,y$ 的式子相加，用 Ginibre 对 $\cos(2\theta_x-2\theta_y)$ 和 $\cos(\theta_b-\theta_w)$ 的正协方差，即得
$$
                      L^{wb}_{xy}\le\int T_xT_y\,d\mu_{wb}
                                                   \quad (x\ne y).
                                                                    \tag{5}
$$
对角用一次矩足够。于是非对角的 (3) 左侧只须考察外链的两枚实际标记。对 $A$ 分边长 $d$ 的小胞并加厚一层，任一子胞 $B$ 上的二次标记和在终点也落在其固定加厚内时，由[相对高矩 (2)](../interiorbox/power.md)支付。对与其相距 $\asymp t$ 的终点用该文 (3)，再对 $t\ge d$ 按二进壳求和，得到
$$
    \sum_{b\in A}\int T_B^2\,d\mu_{wb}
                \lesssim h(B^*) m_d^2(1+X_R/X_d),
$$
$B^*$ 是固定加厚，$\sum_{d\le t\lesssim R} t^3 g_t\lesssim X_R$ 由无纯接触得到。故全部近对角 $|x-y|\le d$ 在归一后至多付
$$
                 C (m_d/m_R)^2 X_R/X_d\lesssim (d/R)^{1/2} .
$$
最后用 $b_d/b_R\lesssim(R/d)^{7/4}$ 和滑动红外 $X_R/X_d\lesssim (R/d)^2$。对角本身用 $1/m_R=o(1)$。若只有 $x$ 接近终点，则由一访式该处时间的期望为小量，乘上总时间用高阶矩插值。另一处同理。这样可以先在三者两两分离处使用 (1)、(2) 的弱极限再放开间隔，得到 (3)。

在任意一组测试下，有限正测度积分的矩阵都是完全正的，有限维完全正锥由非负单位向量外积的紧性可知闭。故先用非负终点测试，随后以可数个有理球及微分定理得到几乎处处的 (4)，再用可数连续测试的稠密性延拓。

由此，令 $\nu_R$ 是[外端桥](residue.md#终点周围的两个不同比例)的未归一测度，$\mathcal T$ 是它的定标时间，则有
$$
 \begin{aligned}
   &\lim_R\int f(b)\mathcal T(dx)\mathcal T(dy)\,d\nu_R
                 -\lim_R\int f(b)\tau(dx)\tau(dy)\,d\mathfrak D_R\\
   &\qquad = \alpha\!\int f(b)G(x-y)
            [\lambda(x)G(y-b)+\lambda(y)G(x-b)]\,db\,dx\,dy .
 \end{aligned}
$$
这是一、二矩上的差分关系。没有构造把外链和损失圈放在一起并逐轨迹相减的耦合，也未证明 (4) 的核为零。
