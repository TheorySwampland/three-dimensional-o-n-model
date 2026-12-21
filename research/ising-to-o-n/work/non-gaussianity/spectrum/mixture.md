# 端点指数相同而全部向内纪录只有局域核

**协方差例子，待复核。** 这是检验选尺度方法的正谱族，不是单位圆 Gibbs 态。[原有质量混合](../../os/mixture.md)给出 $4/3$ 与 $2$ 的下、上指数。这里使两个指数都恰为 $3/2$，同时让普通平方泡图在**所有**大半径相对末尺度发散。即使只要求很小的正次幂向内比较，仍看不到非局域的极限逆核。若要求幂为 $3/2$，每个这样的极限恰好都是有正质量的单个自由核。

这说明即使知道 [W 下的普通二点指数限制](../../large-charge/conedrop.md)、[严格端点](../../large-charge/strictendpoint.md)及[全部大半径的严格下界](../../large-charge/strictreflection.md)，也不能只靠这些二点信息，在[消去最近配对](../mirror/pair.md)所要求的纪录上取得[预测的逆能量障碍](../../large-charge/positiveobstacle.md)。对真实 XY 还可使用格点电荷、开迹、条件律或局部性。

## 构造

用三维格点 Yukawa 核 $J_R=(-\Delta+R^{-2})^{-1}$，$\Delta$ 为最近邻离散 Laplace 算子。对充分大的固定 $j_0$ 及 $j\ge j_0$，置
$$
     L_j=\lfloor j^{3/2}\rfloor,\qquad R_j=2^{L_j},\qquad
     T_j=2^{j^{3/4}},\qquad w_j=T_j/\sqrt{R_j} .
$$
定义
$$
            G(x)=c\sum_{j\ge j_0}w_j J_{R_j}(0,x),\qquad G(0)=1 .
$$
沿用[原有构造的逐项性质及 (1)](../../os/mixture.md#三维格点的质量混合)。核正定，立方对称，对坐标点面、键面与面对角点面反射正，具位置比较与滑动红外界。记 $g(n)=G(ne_1)$，$X_n=\sum_{Q_n}G$，$D_n=X_n^2/n^3$，$\mathcal B_n=\sum_{Q_n}G^2$，$Q_n$ 为最大范数盒。

$L_{j+1}-L_j\sim3\sqrt j/2$，$T_{j+1}/T_j\to1$，故 $w_{j+1}/w_j\to0$ 而 $w_{j+1}R_{j+1}^2/(w_jR_j^2)\to\infty$。对 $R_j\le n\le R_{j+1}$，
$$
 \begin{aligned}
 X_n&\asymp w_j R_j^2+w_{j+1}n^2 ,\\
 \sqrt{D_n}&\asymp T_j(R_j/n)^{3/2}
                          +T_{j+1}(n/R_{j+1})^{1/2} .                \tag{1}
 \end{aligned}
$$
这是把 $X_n\asymp\sum_l w_l\min(n^2,R_l^2)$ 分成两段。又有
$$
         c w_{j+1}/n\le g(n)\le C X_n/n^3 .
$$
因此 $n^{3/2}g(n)\gtrsim T_{j+1}\sqrt{R_j/R_{j+1}}\to\infty$，同时 $\sqrt{D_n}\lesssim T_{j+1}$。特别地
$$
     X_n=n^{3/2+o(1)},\quad g(n)=n^{-3/2+o(1)},\quad
     \frac{X_n}{n^{3/2}}\longrightarrow\infty .
$$
按[原构造的反射差分和](../../os/mixture.md#原始反射差分和仍有正下界)，保留 $j+1$ 项的差分和 $j$ 项的触面因子，下界为固定正常数乘 $w_jw_{j+1} R_j$，此处该数甚至趋于无穷。

## 所有尺度的泡图

每个 $l\le j$，在 $R_l/2<|x|_\infty\le R_l$ 上只留第 $l$ 项，平方和至少为 $c w_l^2 R_l=c T_l^2$，这些壳互不相交。反向，由位置比较，半径 $2^i$ 的倍壳至多贡献 $C D_{2^i}$，按 (1) 在任意 $[L_l,L_{l+1}]$ 内求和至多为 $C(T_l^2+T_{l+1}^2)$。所以
$$
          \mathcal B_n\asymp \sum_{l\le j} T_l^2
                 \asymp j^{1/4} T_j^2,\qquad
              D_n/\mathcal B_n\lesssim j^{-1/4}\longrightarrow0 .
                                                                    \tag{2}
$$
末个双边估计用 $j^{3/4}-l^{3/4}\ge c(j-l)/j^{1/4}$，在 $j-l\le j^{1/4}$ 时差有界。特别地，泡图远超过对数，却仍为 $n^{o(1)}$。

## 每种二点极限

按 $X_n$ 归一，若沿子列有 $n/R_l\to a\in(0,\infty)$，$l\to\infty$，则只有第 $l$ 项留下，极限谱为
$$
                          C_a/(|p|_2^2+a^2),\quad C_a>0.              \tag{3}
$$
若 $n/R_j\to\infty$ 且 $n/R_{j+1}\to0$，极限谱只能为
$$
                           c_0+c_1/|p|_2^2,\qquad c_0,c_1\ge0,
                        \qquad c_0+c_1>0 .                          \tag{4}
$$
确实在 $[-\pi n,\pi n]^3$ 上
$$
          \frac{\widehat G(p/n)}{X_n}
         =\frac c{X_n}\sum_l
              \frac{w_l n^2}{2n^2\sum_i(1-\cos(p_i/n))+n^2/R_l^2}.
$$
由 (1) 分段求和，整体受 $C(1+|p|_2^{-2})$ 控制。在第一种情形，其余项在每个 $p\ne0$ 处趋零，取点态极限得到 (3)。第二种情形，$l\le j$ 的和只留下常数项 $c w_j R_j^2/X_n$，$l>j$ 的和留下 $|p|_2^{-2}$ 的系数 $c w_{j+1} n^2/X_n$，各自误差趋零。两者都可先抽系数子列再用支配收敛，以单位盒质量为一确定共同倍数。这些情形穷尽再抽取后的所有极限。

因此在
$$
           \frac{X_s}{X_n}\le C_*(s/n)^\rho
                          \qquad(1\le s\le n)                        \tag{5}
$$
的任一列上，$C_*,\rho>0$ 固定，(4) 中必有 $c_0=0$，因 $t\downarrow0$ 时归一的 $Q_{tn}$ 质量须趋零。故仅有 (3) 或纯无质量核，逆核均为局域。若 $\rho=3/2$，在第二种情形 (1) 还给出 $D_n/D_{R_j}\to0$，与 (5) 矛盾。所以只剩 (3)。确有无穷多个这样的尺度，例如取 $n=R_j$，由 (1) 得 (5)。

另一方面，取 $n$ 为 $R_j\sqrt{w_j/w_{j+1}}$ 的整数部分，(4) 两个系数同时为正。把根号换为 $1/4$ 次幂或 $3/4$ 次幂，就分别得到纯接触与纯无质量协方差。故[平稳选择](stationary.md)的第二分支也确有正谱例子。临界归一的平稳高斯格点场可用此核作协方差，全部 Wick 公式成立，但没有单位自旋约束。

## 附加一个二点表

为单独检查两个电荷的**数值**条件，可另取
$$
       U(x)=c'\sum_{j\ge j_0}(w_j/j)J_{R_j}(0,x),\quad U(0)=1,\qquad
       K(x)=\theta^2 U(x)^2+(1-\theta^2)\mathbf1_{\{x=0\}},
                           \quad 0<\theta\le1 .
$$
平方与正组合保持反射正性。对 $R_j\le|x|_\infty=n\le R_{j+1}$，有 $U(x)/G(x)\asymp1/j$，事实上渐近于 $c'/(cj)$。验证时保留第 $j,j+1$ 项。由原构造的 $J_R(0,x)\lesssim R^2/n^3$，较早的项至多为 $Cw_{j-1}R_{j-1}^2/n^3$，除以第 $j+1$ 项的下界 $c w_{j+1}/n$ 后为 $O(2^{-c_*\sqrt j})$。较晚的项用 $Cw_{j+2}/n$ 同理。乘以各个 $1/l$ 后误差相对主项仍趋零。

取固定小的 $\theta$ 可保证 $K(x)\le G(x)^2$。于是 $K(x)=o(G(x)^2)$，$q(n)=\sqrt{K(ne_1)}/g(n)\asymp1/j$，且对每个固定 $t>0$，$q(\lfloor tn\rfloor)/q(n)\to1$。相同分壳给出
$$
           \sum_{Q_n} K\asymp j^{-2}\mathcal B_n=n^{o(1)},
$$
其中左端仍趋于无穷。这里 $K$ 并非所造高斯场的真实同点荷二关联。这个附表只说明加入零融合比、荷二次幂上界和[纪录传递 (2)](transfer.md)的数值限制也不能排除上述情形。
