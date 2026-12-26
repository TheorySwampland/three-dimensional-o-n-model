# 实局部空间的一次热迹比较

**条件定理，研究推导待复核。** 用[纯单位点的局部传递](packet.md#输入和强收敛的含义)，采用其中的连续真实 GG 处方和强收敛。自旋端用[真实整数荷与流](../current/harmonic.md)的 S12 条件。下文的“热”只指能量半群。不对物理质量求导。

## 一个双锥和一段时间

取直立双锥 $O_r=\{(s,x): |s|+|x|<r\}$。与[局部收缩的高斯宽度](../phasebox/width.md)不同，本页只用内部行列式扇区，局部算子不限制范数。定义实 Hilbert 空间
$$
 E_R(r)=\overline{\{A\Omega_R:\ A=A^*\in\mathcal F_R(O_r),
                     \ \gamma_\theta(A)=A,\ \mathfrak c(A)=-A\}},
$$
实内积为复内积的实部。$\gamma$ 是磁荷旋转，$\mathfrak c$ 为荷共轭。$R$ 为物理观察长度，$K_R=R H^{\rm phys}$。$E(r)$ 在 XY 端用普通磁代数 $\mathcal M(O_r)$、真空 $\Omega$ 和 $H$ 定义。所有算子有界时作上述闭包已包括局部自伴场的真空向量，只要它们从属于相应代数、变换型正确且作用于真空。

给定 $a>r$，在 $E_R(r)$ 中的有限实正交归一组上取
$$
       T_R(r,a)=\sup\sum_j\|e^{-aK_R}v_j\|^2,\qquad
       T_{\rm X}(r,a)=\sup\sum_j\|e^{-aH}w_j\|^2
$$
第二个上确界使用 $E(r)$。这是实线性热传播的 Hilbert–Schmidt 范数平方。可以只用局部自伴算子的真空等时及热传播后两种 Gram 矩阵。总有
$$
                T_{\rm X}(r,a)<\infty,\qquad
                T_{\rm X}(r,a)\le\liminf_R T_R(r,a) .
$$
本页的额外检验是
$$
           \boxed{\quad \limsup_R T_R(r,a)\le T_{\rm X}(r,a).\quad} \tag{1}
$$
固定 GG 质量及同一份单侧，沿全部 $R\to\infty$ 只须一个 $r,a$，比如 $(1,2)$。事实上 $T_R(r,a)=T_{rR}(1,a/r)$，而 $T_{\rm X}$ 只依赖于 $a/r$。故沿全部倍率有 (1) 时，其它任意半径也满足 (1)，传播时间保持同一相对比例。此时并未要求先对每个局部向量指定磁模板。

## 有限组补齐

XY 的[实局域向量](../../../ising-to-o-n/work/xy-cft/modular/local.md#实局域向量)可用形式自伴磁词闭包。把 $a$ 当作一，[四分之一转动 (1)](../radial/quarter.md#结论)表明 $e^{-aH}$ 在 $E(r)$ 上分解成实收缩、$[r/(2a-r)]^D$ 和酉换图，其中 $D$ 为径向能量。[径向热迹](../../../ising-to-o-n/work/xy-cft/screen/trace.md)给有限性，复空间作实空间时迹至多多付二倍。

由[有界局部操作的传递 (1)](packet.md#输入和强收敛的含义)，每个 $w\in E(r)$ 都有强趋于它的 $w_R\in E_R(r)$。确实先保留自伴部分再投影内部型。内部酉变换在对应点词上强收敛，平均可用支配收敛。最后对逼近精度作对角。故对 $E(r)$ 中一组实正交归一基 $w_j$，可选 $w_{R,j}$，保留逐项强收敛，使每个 $R$ 的前 $m_R$ 项实正交归一，$m_R\to\infty$。只要用实 Gram–Schmidt 再逐次加长即可，有限维时取全部。逐项热传播仍强收敛，得所称下界。

设 (1) 成立，任取 $v_R\in E_R(r)$，$\|v_R\|\le1$。沿子列使每个实坐标 $(v_R,w_{R,j})_{\mathbb R}$ 有极限 $c_j$，令 $v=\sum c_j w_j$，则 $\|v\|\le1$。从 $v_R$ 扣去前 $n$ 项实投影，余向量非零时归一化附在该有限组之后，得
$$
 \limsup_R
     \left\| e^{-aK_R}
            \left(v_R-\sum_{j\le n}(v_R,w_{R,j})_{\mathbb R}w_{R,j}
            \right)\right\|^2
      \le T_{\rm X}(r,a)-\sum_{j\le n}\|e^{-aH}w_j\|^2 .
$$
送 $n\to\infty$，得到 $e^{-aK_R}v_R\to e^{-aH}v$ 强收敛。于是
$$
 \boxed{\qquad
       b(K_R)v_R\longrightarrow b(H)v
                       \quad\big(b\in C_0([0,\infty))\big).
 \qquad}                                                            \tag{2}
$$
先用紧支的 $b$ 移走指数，再一致逼近。若另有向量能谱一致紧，则可直接取 $b=1$。这一步得到的是 $v$ 属于**原磁实闭包**，只知它与每个类空外词的内积实值时尚须另处理双锥对偶。
