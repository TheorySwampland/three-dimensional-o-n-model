# 正 Maxwell 留数与多点 Coulomb 交叉项

**研究推导，待复核。** 取[第二重缩放](window.md#实际单点的第二重缩放)中的原 GG 费用，固定物理质量参数 $t$，假设右侧真空的[零质量原子](../guard/equality.md#结论) $W=w_{t+}>0$。令
$$
   C=c_e^2=\frac{e^2}{4\pi^2},\qquad
   \beta_0=\frac1{2C},\qquad \beta=\frac1{2CW},\qquad
   U=\sum_i g_i,\qquad
   S=\sum_i\frac{b_i^2}{4\pi},\qquad
   P=\sum_{i<j}\frac{b_i b_j}{4\pi|x_i-x_j|}.
$$
$g_i$ 的端点为 $x_i$，所以 $\operatorname{div}U=\rho$。由[恒源 Hessian 的对偶式 (3)](../guard/physical.md#平行四边形)及 Maxwell 下界，
$$
   \beta_0|u|^2\le A(u)\le\beta|u|^2,\qquad A(u)\sim\beta |u|^2\quad (u\to0).
$$
因此
$$
               H_\infty=\sum_i4\pi\int_1^\infty r^2
                              A(|b_i|e_1/(4\pi r^2))\,dr
$$
有限。它只依赖各荷的模和 $A$。记 $I_T(v)=\mathcal I_{\rho_T}(V)$，$v(x)=T^2V(Tx)$。

## 结论

在强缓增分布空间有等紧变分极限
$$
 \boxed{\begin{aligned}
       T\big(I_T(v)-H_\infty\big)
                     &\xrightarrow{\ \Gamma\ } \beta\|v-U\|_2^2+2\beta P,\\
       T\left(I_T(v)-\tfrac12\sum_i\min I_T^{i,\circ}\right)
                     &\xrightarrow{\ \Gamma\ } \beta\|v-U\|_2^2+\beta(S+2P).
 \end{aligned}}                                                    \tag{1}
$$
有限当且仅当 $v=U+w$，$w\in L^2$ 且无散。允许两边减去任意固定实 Schwartz 窗的 $v(F)$。特别
$$
              \min I_T=H_\infty+
               \frac1{4\pi CW T}\sum_{i<j}\frac{b_i b_j}{|x_i-x_j|}
                       +o(T^{-1}).                                 \tag{2}
$$
若 $I_T(v_T)-\min I_T=o(T^{-1})$，则 $v_T\to U$ 于强缓增分布。对每个 $\eta>0$ 还有
$$
       \int \min(1,\min_i |x-x_i|^{1+\eta}) |v_T-U|^2 dx
                                                 \longrightarrow0 . \tag{3}
$$

在[固定 $T$ 的单点大荷输入](window.md#测度的读法)下，先按该页内极限，再送 $T$。实际 $Y$ 的速度为 $s=L^3/T$，同模单位对归一的 $\Xi$ 的费用为 (1) 第二行的极限，除以总质量后为 $\beta\|v-U\|_2^2$。用 $\Pi$ 记 $L^2$ 上横向正交投影，则
$$
      \lim_{T\to\infty}\lim_{\rm in} s^{-1}
              \log\Xi[e^{sY(F)}]
          =U(F)+\tfrac12 CW\|\Pi F\|_2^2-\beta(S+2P).              \tag{4}
$$
实偏置并概率归一后以同速度指数集中到 $U+CW\Pi F$。这些结论不预设固定荷的二点平台严格为正，也没有证明固定荷量和固定格距下的远距尾存在同一系数。

## 计算有限部分

有 $T d_T\to\beta$，$B_T(u)\to|u|^2$ 局部一致，
$$
                H_T=H_\infty-\beta S/T+o(T^{-1}).
$$
最后一式对每端用 $r^{-2}$ 积分即可。二次的[有限部分 (3)](spine.md#允许测度集中)为
$$
             E_{|\cdot|^2}(v)=\|v-U\|_2^2+S+2P.                    \tag{5}
$$
确实每端超额等于 $\int |v-g_i|^2$，因 $v-g_i$ 在该端各球层的总通量为零，故有限性恰要求 $w=v-U$ 平方可积无散。展开外域积分，把每个 $g_i$ 在自身的小球内置零后得到平方可积梯度，与 $w$ 正交。其余各小球上该 $g_i$ 有界，漏项趋零。每对不同 $g_i,g_j$ 的交叉积分绝对收敛，分部积分给 $b_i b_j/(4\pi |x_i-x_j|)$。每项自身平方扣至半径一后余 $b_i^2/(4\pi)$。这证明 (5)。

对每份参考表，$S+2P=0$。代入[缩放恒等式及极限 (1)–(2)](window.md#实际单点的第二重缩放)，得到 (1)、(2)。在 $L^2$ 的无散闭子空间完成平方即得 (4)。

## 去点后的强收敛

置 $A_T(u)=T^4 A(u/T^2)$。对 $v_T$ 用 (1) 及极小值收敛知其分布极限只能是 $U$。固定各 $2r$ 球互离的 $r>0$。由[单调球壳下界](spine.md#允许测度集中)及 $A_T\ge\beta_0|\cdot|^2$，$v_T$ 在 $\Omega_r$ 一致平方可积，故也弱收敛于 $U$。且
$$
              \int_{\Omega_r} A_T(v_T)
                     \longrightarrow\beta\int_{\Omega_r}|U|^2 .
$$
下界即[开集下半连续性 (7)](spine.md#共同紧性与下界)乘 $T d_T$ 的极限。上界用总费用收敛，减掉每个 $r$ 球内的超额下极限。后者可先在 $\delta<|x-x_i|<r$ 上用同一开集下界，径向积分收敛，再以非负性令 $\delta\downarrow0$。

在 $\Omega_r$ 上令 $z_T=v_T\mathbf 1_{\{|v_T|\le T\}}$。所删区域体积为 $O_r(T^{-2})$，故 $z_T$ 仍弱趋于 $U$。而
$$
         \beta\|U\|_{L^2(\Omega_r)}^2+o(1)
             \ge(\beta-o(1))\|z_T\|_2^2+\beta_0\|v_T-z_T\|_2^2
$$
的右侧范数均取在 $\Omega_r$。故得强收敛。对 $p<|x-x_i|<2p$，$\int A_T(v_T)\le C(1+p^{-1})$，由总超额有界、径向费用满足二次上界。乘权后该环对 (3) 的贡献至多 $C_\eta p^\eta$。二进求和再缩小 $r$ 即得 (3)。
