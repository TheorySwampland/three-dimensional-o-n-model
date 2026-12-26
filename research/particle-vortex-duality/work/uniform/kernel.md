# 软标量跳跃与短时圆周热核的和差正性

**研究推导，待复核。** 用在[规则格上的全体积夹逼](bracket.md)。这里的关键是用**一份**软标量与**一份**圆周热核做比较，允许半径下穿任意小值。在同一模型上取两份副本时已有[和差核](../gauge/duplicate.md#和差核)，此处两份键权不同。

## 结论

取最大顶点度至多 $D$ 的有限图，边集 $E$。在 $(-\pi,\pi]^E$ 上定义
$$
 \begin{aligned}
   W(b)&=\int\prod_x\left(r_xe^{-\lambda(r_x^2-v^2)^2}dr_x\right)
          \prod_{l=xy}e^{-(r_x^2+r_y^2)/2+r_xr_y\cos b_l},\\
   H_u(t)&=\sum_{j\in\mathbb Z}e^{-u j^2}e^{ijt},
           \qquad W_u(b)=\prod_{l\in E} H_u(b_l).
 \end{aligned}
$$
存在只依赖 $D$ 的 $K,v_0,L_0$，使
$$
       v\ge v_0,\qquad \lambda v^2\ge L_0,
           \qquad u=K/v^2
$$
时，下面的积分核在独立链角 Haar 空间上半正定，
$$
          \boxed{\qquad W_u(B+C)W(B-C)\succeq0.\qquad}             \tag{1}
$$
同一结论允许各点有不同 $v_x\ge v$ 及 $\lambda_x v_x^2\ge L_0$。只固定半径 $r_x\ge v/2$ 时不要单点势，结论也成立。图的大小不进入常数。

## 一条链的 Fourier 矩阵

记 $I_j(\rho)$ 为 $e^{\rho\cos b}$ 的 Fourier 系数。在每一根链上，$H_u(B+C)e^{\rho\cos(B-C)}$ 的 Fourier 矩阵按 $e^{ijB-ikC}$ 展开为
$$
       M_\rho(j,k)=\mathbf1_{j\equiv k\bmod2}
               I_{(j+k)/2}(\rho)e^{-u(j-k)^2/4},
         \qquad D_\rho(j,j)=I_j(\rho).
$$
以下矩阵不等式可先在任意有限截面上读。若 $0<u\le1$，$u\rho\ge K_1$，$K_1$ 是充分大的绝对常数，则
$$
 \begin{split}
     M_\rho&\succeq e^{-C/u}D_\rho,\\
     \left\|D_\rho^{-1/2}M_{\rho'}D_\rho^{-1/2}\right\|
            &\le C u^{-1/2}\qquad(0\le\rho'\le\rho).
 \end{split}                                                       \tag{2}
$$
第二行只用 Bessel 比。令 $a_j=I_{j+1}(\rho)/I_j(\rho)$，它随 $j$ 不增，由[两份 Poisson 的差与对数凹](../lattice/villain.md#从余弦串联传递配对)。递推式 $a_{j-1}^{-1}=2j/\rho+a_j$ 得
$$
    0\le a_j^{-1}-a_{j-1}^{-1}\le2/\rho.
$$
对 $j\ge1$，$a_{j-1}\le1$，故 $\log(a_{j-1}/a_j)\le2/\rho$。在零处由 $a_0^{-1}-a_0\le2/\rho$ 得上界 $4/\rho$，负指标用对称性。离散二次求和得
$$
       \frac{I_{(j+k)/2}(\rho)}{\sqrt{I_j(\rho)I_k(\rho)}}
                       \le e^{C(j-k)^2/\rho}.
                                                               \tag{3}
$$
$\rho'$ 的分子更小。因此按行求和即得第二行。

## 按复高斯链分出短时间

下面证明 (2) 第一行。取 $N$ 步二维高斯游走，从 $x_0=(\sqrt\rho,0)$ 出发，每步协方差 $I/N$，指定末点半径 $\sqrt\rho$。末角 $b$ 的密度正比于 $e^{\rho\cos b}$。写 $s_i$ 为沿途的半径，$s_0=s_N=\sqrt\rho$。在极坐标中，给定所有半径后，各步角差独立，密度正比于 $e^{N s_{i-1}s_i\cos t}$，因为末角仍自由。于是
$$
    \frac{I_j(\rho)}{I_0(\rho)}=E B_j(s),\qquad
    B_j(s)=\prod_{i=1}^N\frac{I_j(Ns_{i-1}s_i)}{I_0(Ns_{i-1}s_i)} .
                                                               \tag{4}
$$

取事件 $A=\{\min_i s_i\ge\sqrt\rho/2\}$。有绝对 $a>0$，使**每个** $j$ 及 $N$ 都满足
$$
            E(\mathbf1_{A^c}B_j)\le C e^{-a\rho} E B_j .           \tag{5}
$$
先看 $j=0$。末角满足 $\cos b<7/8$ 的概率至多 $C e^{-a\rho}$，分母可在 $|b|\le1/\sqrt\rho$ 下界。其余末点的线性插值第一坐标都至少为 $7\sqrt\rho/8$。高斯桥的中心偏差与 $Y_i-iY_N/N$ 同律，$Y$ 为零起点的同方差高斯游走。对 $e^{tY_i^{(1)}-t^2 i/(2N)}$ 用极大不等式并取正反号，得 $\Pr(\max_i|Y_i^{(1)}|>w)\le2e^{-w^2/2}$，故 (5) 对 $j=0$ 成立。

去掉各点正因子，半径链的密度是 $\prod_i I_0(Ns_{i-1}s_i)$。每个相邻核二阶子式非负，由 $I_0$ 的非负幂级数成对交换两个幂次即得。给定当前半径，下一步核还乘只依赖下一步的余段积分，故随当前半径按似然比递增。用独立均匀变量依次取分位数，所得所有半径都是这些独立变量的不减函数。因此递增函数正相关，逐个独立坐标应用一维同序不等式即可。$B_j$ 递增由[单键比的双角平方](radius.md#有限图上逐点的尾界)。与 $\mathbf1_{A^c}$ 负相关就给 (5)。这一步保住了极大 Fourier 指标的相对误差。

在 $A$ 上取
$$
               t(s)=\sum_{i=1}^N (2Ns_{i-1}s_i)^{-1}\le2/\rho.
$$
对每个固定 $j$，$B_j(s)=e^{-t(s)j^2}+o_N(1)$ 在 $A$ 上一致。确实在 $w\to\infty$ 时，$w(1-I_j(w)/I_0(w))\to j^2/2$，用变元 $\sqrt w\,b$ 及 $1-\cos b\asymp b^2$ 即得。由于 $w\ge N\rho/4$ 且所加 $1/w$ 总和有界，余项一致。固定 $\rho$ 后，$\mathbf1_A$ 限制下的 $t(s)$ 有子列弱极限 $\nu$，支在 $[0,2/\rho]$。这同一份测度给全部整数 $j$ 的分解
$$
  I_j(\rho)=I_0(\rho)\int e^{-tj^2}d\nu(t)+e_j,
               \qquad 0\le e_j\le C e^{-a\rho} I_j(\rho).         \tag{6}
$$
只需存在这样一份分解，无需选取随 $\rho$ 可测的子列。

## 单键下界

先以 $e^{-tj^2}$ 代替 $I_j(\rho)$ 作矩阵，再以它的对角元平方根在两边归一。在每个奇偶块取 $j=2p+\epsilon,k=2q+\epsilon$，得到
$$
                   e^{-(u-t)(p-q)^2}.
$$
只要 $u\rho\ge4$，便有 $u/2\le u-t\le u$。由一维 Poisson 求和，
$$
   \inf_\theta\sum_{p\in\mathbb Z}e^{-w p^2}e^{ip\theta}
         \ge\sqrt{\pi/w}\,e^{-\pi^2/(4w)}
         \ge e^{-C_0/u},\qquad u/2\le w\le u .
$$
故首项积分所得矩阵至少为 $e^{-C_0/u}$ 乘它自己的对角。余项 $e_j$ 按 (3) 以整个 $D_\rho$ 归一后，算子范数至多 $C u^{-1/2} e^{-a\rho}$。取 $u\rho\ge K_1$ 足够大即得 (2)。特别，比较时间可以取 $K/v^2$，无需大到 $1/\log v$。

## 低半径的连通分量

取 $K\ge4K_1$。把各链的径向高斯因子并入顶点，得到相互独立的先验
$$
   d\pi_x(r)\propto r e^{-\lambda_x(r^2-v_x^2)^2-d_x r^2/2}\,dr,
$$
$d_x$ 为顶点度。对每个 $x$ 独立取一份 $r_x^+$ 满足 $r_x^+\ge v_x/2$，一份 $r_x^-$ 满足 $r_x^-<v_x/2$，各按相应条件分布。给低值的相对权 $p_x$ 取两事件概率之比。按 $r^2$ 完成平方，中心 $v_x^2-d_x/(4\lambda_x)\ge3v_x^2/4$，故
$$
                p_x\le C e^{-a_1\lambda_x v_x^4}.
$$
先固定所有 $r_x^\pm$，并将每条链的 Fourier 指标限制到任意共同有限范围。除去正数，待证矩阵为
$$
         \sum_{S\subset V}\Big(\prod_{x\in S}p_x\Big)
               \bigotimes_{l=xy} M_{r_x(S)r_y(S)},
\qquad r_x(S)=\begin{cases}r_x^-&x\in S,\\r_x^+&x\notin S.\end{cases}
                                                               \tag{7}
$$
在两侧乘 $\bigotimes_l M_{r_x^+ r_y^+}^{-1/2}$。此时未接触 $S$ 的链给单位算子，其余每链算子范数至多 $e^{C_1/u}$，由 (2) 两行合用。$S$ 的不同连通分量使用互不相交的链集，故一个连通分量 $C$ 给一枚自伴算子 $A(C)$，不同分量间相乘。取 $L_0,v_0$ 充分大便有
$$
       \|A(C)\|\le
           \left(C_2 e^{-a_1 L_0 v^2+D C_1/u}\right)^{|C|}
                         \le \varepsilon^{|C|}
$$
其中 $\varepsilon$ 可依 $D$ 预先取得任意小。

为见 (7) 的正性，暂再把各 $p_x$ 乘同一 $s\in[0,1]$。记 $P(H)$ 为允许集 $H\subset V$ 中对 $S\subset H$ 求和的已归一算子，$P(\varnothing)=I$。对 $i\in H$，
$$
       P(H)=P(H\setminus\{i\})+
          \sum_{i\in C\subset H} A(C) P(H\setminus N(C)).
$$
只取连通 $C$，$N(C)$ 包含本身及全部邻点。对 $|H|$ 归纳，所有 $P(H)$ 可逆且
$$
      \left\|P(H)P(H\setminus\{i\})^{-1}-I\right\|\le1/2 .
$$
事实上把 $P(H\setminus N(C)) P(H\setminus\{i\})^{-1}$ 顺序拆成逐点删除的有序乘积，每步范数至多二，总计至多 $2^{(D+1)|C|}$。含 $i$ 的大小 $j$ 连通集至多 $\max(1,D)^{2j}$ 个，故取 $\varepsilon$ 充分小即可闭合归纳。没有交换相交分量对应的算子。所有 $P(H)$ 自伴，随 $s$ 从 $I$ 连续变动且可逆，故始终正定。

恢复两侧的矩阵，再对 $r^\pm$ 积分，有限 Fourier 截面均半正定。有限图的正四次势使核连续，三角多项式稠密，即得 (1)。
