# 有序态每个横向方向只有一个向量长波

取三维最近邻铁磁单位球面模型，$N\ge5$，$0<\beta<\infty$。设 $\nu$ 是零场平移遍历 Gibbs 态，磁化为 $m e_X$，$m>0$。记 $Y$ 为任意单位横轴，$D_Y$ 为整体旋转生成元，约定 $D_Y Y=X$、$D_Y X=-Y$。写
$$
         V_R(F)=R^{-5/2}\sum_{x\in Q_R}(F\circ\tau_x-\nu F),\qquad
         a_2=\nu(X_0^2-Y_0^2)>0 .
$$

## 定理

[横向向量空间](vector.md#有序态的向量长波空间) $\mathcal H$ 为一维。准确地，对任一局部实多项式 $F$，若它在 $Y$ 轴反号下为奇、在其余每根横轴反号下为偶，则
$$
         \boxed{\qquad
            \lim_{R\to\infty}
                \left\|V_R\left(F-\frac{\nu(D_Y F)}m Y_0\right)\right\|_2=0.
             \qquad}                                                   \tag{1}
$$
这里的反号只变自旋分量，不改格点位置，不需要空间立方对称。对[三点算子](form.md)，由此得
$$
  \boxed{\quad
    [XY]=\frac{a_2}{m}[Y],\qquad
    \rho=1,\qquad
    \Gamma=\frac{a_2}{m^2}[Y]\otimes[Y],\qquad
    \gamma=a_T^2\frac{a_2}{m^2}.
  \quad}                                                               \tag{2}
$$
$\rho$ 是[路径分解](splice.md)的质量，故从任一固定点出发的两种完整路径律相同，包括所有连续衰减参数。纵向标量响应不在 (1) 的奇偶类内。

## 从两个标号到一个

[局部访问权](decorate.md)已给出 $Y_i X_j W_p$ 与 $Y_0 X_0$ 的长波共线性，对任意固定 $i,j$ 及任意有限点削弱 $p$ 成立。这里 $W_p=\exp(\beta\sum_{uv}(p_u p_v-1)s_u\cdot s_v)$，$0<p_u\le1$。为简明，使用半范数
$$
                         \|F\|_{\rm w}=\limsup_R\|V_R(F)\|_2 .
$$
模掉零半范数的空间中，每个一维子空间闭。$\|Y_0 X_0\|_{\rm w}>0$，因 $\nu D_Y(X_0 Y_0)=a_2$，见[旋转下界](vector.md#有序态的向量长波空间)。对任意固定局部读数 $A$，记其在 $Q_l$ 的平移平均为 $\bar A_l$。由[最大相关](../../continuity/maximal.md)有
$$
      \|\bar A_l-\nu A\|_2=O_A(l^{-1/2}),\qquad
      \|B\|_{\rm w}\le C\sqrt{1+l}\,\|B\|_2
                    \quad(B\text{ 支在半径 }l\text{ 的盒中}).
                                                                        \tag{3}
$$
固定平移和固定 $l$ 的平均不改变长波向量，因为归一化后边界误差趋零。

取 $A=Y_i W_p$，均值为零。用 $\bar X_l$ 表示 $X$ 的块平均。则
$$
         \|\bar A_l(\bar X_l-m)\|_2=o(l^{-1/2}).
$$
事实上 $\bar A_l$ 一致有界且趋零，$l(\bar X_l-m)^2$ 由[纯态高斯支配](../../continuity/ergodic.md#一任何平移不变态的高斯支配)一致可积。由 (3)，$\bar A_l\bar X_l$ 在长波半范数中趋于 $mA$。每个固定 $l$ 的乘积都是前述两个标号读数的有限线性组合，故
$$
                Y_i W_p\ \text{与}\ XY\ \text{长波共线}.               \tag{4}
$$
这包括 $p=\mathbf1$，而 $Y$ 不是零向量。因此这一条直线也由 $Y$ 张成。

所有这些读数都是光滑局部函数，按[旋转得分](palm.md#由-ward-恒等式得到绝对连续的一部分)，$\|A\|_{\rm w}=0$ 蕴含 $\nu(D_Y A)=0$。故 (1) 对 (4) 立即成立，且
$$
               A_i^p=(I a_T/m)\,\nu_p X_i .
$$
确实 $D_Y W_p=0$，用 $L_Y$ 配对即可。因此由路径转移公式 $\mathbb P_A=\mathbb P_m$。这一步没有预设两种路径间的奇异部分为零。以下只为取得更一般的 (1) 才需要条件重构。

## 全空间的向量重构

若局部向量 $B$ 对全部 $O(N)$ 变换协变，$B^Y$ 是它的 $Y$ 坐标，则对任意充分大的同心 $\ell^1$ 格球 $D$，$\gamma_D^\zeta(B^Y)$ 可在所有外界上一致逼近为
$$
          \sum_{s=1}^k c_s\gamma_D^\zeta(Y_{i_s}W_{p_s}),
             \qquad i_s\in D,\qquad p_s=1\text{ 于 }D^c .             \tag{5}
$$
这里只需有界可测 $B$。给出与[单次横向重构](vector.md#高斯化后的线性系数)的区别。取符号外界测度消去 (5) 全部测试，分母吸入测度。在该文的内区计算中，直接以整个 $D$ 作积分区域，边界 $S$ 是 $D$ 的内边界，外邻居和 $H_j=\beta\sum_{k\notin D,\,k\sim j}s_k$ 是 **$N$ 维**。每个 $p_j$ 独立变化于 $(0,1)$，所以乘回 $p_{i_s}$ 后，插入就是长度 $p_{i_s}$ 的 $Y$ 分量，边指数也恰是这些变长向量的铁磁权。无须从一个可见坐标间接得到半径变化。

对全部半径作解析延拓和高斯积分，[向量预解式 (2)](vector.md#高斯化后的线性系数)直接成立，维数取 $d=N$。由[任意固定维数的端口构造](../../embedding/association/projection.md#证明)，在足够大的格球上可令 $R_{SS}$ 逼近 $VV^{\mathsf T}$，$V$ 变化于非空开集。故与该文 (3) 完全相同，符号测度消去 $H_Y$ 乘任何 Gram 矩阵的多项式。其中 $H_Y$ 是外邻居和矩阵的 $Y$ 列。由[向量列空间论证](vector.md#向量与矩阵列空间)，$B^Y$ 的条件积分也被消去，得 (5)。这里未在真实格点配分中进行辅助图的删点。

固定 $D$ 后令逼近误差趋零，按[固定窗误差到长波](../../embedding/association/axis.md#三维长波的局部重构)，条件中心化余量的长波为零，条件均值误差的长波半范数至多为一致误差乘 $C_D$。故 (5) 与 (4) 给出全部这类 $B^Y$ 的长波都与 $Y$ 共线。

## 由全空间协变到横向协变

设 $A=Y_i P((X_j)_{j\in D_0})$，$P$ 为局部实多项式。记 $M_l$ 为 $s$ 的块平均，$\Delta_l=M_l-me_X$。在每个平移项里，把 $X_{x+j}$ 替换为 $s_{x+j}\cdot M_l/m$，得到
$$
        B_l=\frac1{|Q_l|}\sum_{x\in Q_l}
             s_{x+i}P\left((s_{x+j}\cdot M_l/m)_{j\in D_0}\right).
$$
这是全空间协变的局部向量。展开其 $Y$ 分量，
$$
 B_l^Y=\bar A_l+
        \frac1m\sum_\alpha \Delta_l^\alpha\bar C_{\alpha,l}
        +O_P(|\Delta_l|^2),\qquad
 C_\alpha=Y_i\sum_{j\in D_0} s_j^\alpha\partial_jP .
$$
常数可依赖固定的 $m$。二次余项由四阶高斯支配在普通二阶范数为 $O(l^{-1})$。同第一节的统一可积性论证，$\Delta_l^\alpha(\bar C_{\alpha,l}-\nu C_\alpha)$ 在二阶范数为 $o(l^{-1/2})$。取 $\alpha\ne Y$ 时 $\nu C_\alpha=0$，因为 $Y$ 反号。故由 (3)，
$$
                 \left\|B_l^Y-A-\frac{\nu C_Y}{m}Y_0\right\|_{\rm w}
                         \longrightarrow0 .
$$
$B_l^Y$ 和 $Y_0$ 都在同一条长波直线上，因此 $A$ 也在。

最后对 (1) 的一般 $F$，按[横向表示](shear.md#横向表示的限制)只须保留横向标准表示的 $Y$ 分量。对该分量使用[一次横向条件重构](vector.md#一次横向插入的条件重构)的式 (1)，逼近读数正是本节的有限线性组合。未要求空间对称，以上半范数和有限窗误差的证明也均无需这项假设。于是仍有共线性。再以 $D_Y$ 确定系数，证毕。

## 三点系数

既然 $\mathcal H$ 是一维，$w=(m/a_T)[Y]$，$\psi=[XY]=(a_2/m)[Y]$。按[三点算子的 Ward 恒等式](form.md#ward-向量)，$\Gamma w=\psi$，所以 $\Gamma=(a_2/m^2)[Y]\otimes[Y]$，得到 (2)。特别地，[同点二次插入的条件期望](isolate.md#有序自旋上的应用)中的系数就是 $a_2/m^2$。这是关于已给定全部自旋长波后的条件均值，未证明该插入在其它方向没有剩余方差。
