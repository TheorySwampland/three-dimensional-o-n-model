# 正场能量涨落中的磁化因子

研究推导，待复核。三维最近邻单位球面，任意固定整数 $N\ge2$，三个格方向的耦合允许不同，均在正紧区间，纵向实场 $0<h\le1$。用 $p(\mathbf J,h)$ 表示每点压强，$M=\partial_h p$。在齐次各向同性情形用 $\partial_\beta=\sum_j\partial_{J_j}$。

## 结论

对每个格方向 $j$，以及三向一起变动时，有
$$
  \boxed{\quad
      p_{J_jJ_j}\lesssim
       \min\{h^{-2/3},\ h^{-1/3} M^{-3}
                          \log(2+M^3/h^{1/3})\},
              \qquad M p_{J_jJ_j}\lesssim h^{-5/9}.
        \quad}                                                      \tag{1}
$$
在有限偶周期上右端可加 $o_V(1)$，且第一式的费用适用于任意系数模至多一的能量和方差除体积。体积余项在场的正紧集上一致。于是
$$
  \boxed{\begin{aligned}
       |\partial_{J_j} M|&\lesssim h^{-7/9},\\
       |\partial_{J_j}p(\mathbf J,h)-\partial_{J_j}p(\mathbf J,0)|
                                                &\lesssim h^{2/9},\\
       |\partial_{J_j}p(\mathbf J,h)-\partial_{J_j}p(\mathbf J',h)|
                            &\lesssim |\mathbf J-\mathbf J'|^{1/4}.
  \end{aligned}}                                                     \tag{2}
$$
末行对 $0\le h\le1$ 一致。体极限二阶导数界可读作有限图上极限，也可读作沿直线的几乎处处界，积分结论不需要逐点二阶可微。

## 待补的比例

先在偶周期盒上以 $M$ 记当时的磁化。若 $M\le h^{1/9}$，由[全维实场能量界 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md#结论)即得。否则令
$$
       z=h^{1/3}/M^3<1,\qquad \ell=\log(2/z),\qquad
       p_0=c_1 h^{1/3} M/\ell .
$$
对一个方向上的一份匹配，取[按长度扫描](order.md#一遍扫描)中 $\gamma_i=c_0=\gamma$ 为[长度通道](laguerre.md)允许的充分小固定数，入选率 $p_0$，门槛 $m=M/2$。则
$$
                 V^{-1}\sum_i\Pr(D_i)\lesssim z+o_V(1).             \tag{3}
$$
为证，在全部原自旋给定后，用同方向全部边的独立长度报告生成所需的记录。第一次扫描的每份历史都包含于该试验的信息，各自有不同的截止点。取
$$
         r=c_2 M^2/\ell,\qquad \sqrt{p_0}\le r ,
$$
后者由 $z\ell\lesssim1$ 先选小 $c_2$ 再选小 $c_1$ 达成。将周期盒分成长宽均在 $[1/r,3/r]$ 的块。以 $P$ 为逐块减去平均的正交投影。离散 Poincaré 给 $P(-\Delta)^{-1}P\preceq C r^{-2}I$。对每个 $i$ 的条件均值减去同一历史下的所在块均值，在各自的平方上用条件 Jensen，更换成完整记录，再按[有效信息式 (1)](laguerre.md#稀疏高斯长度的有效信息量)合计，得到
$$
      \frac1V\sum_i\mathbb E\left|
            \mathbb E[(P X)_{u_i}\mid\mathcal H_i]\right|^2
                      \lesssim p_0/r+o_V(1).
$$
这里匹配中所有 $u_i$ 不同。块平均与全格均值之差由[梯度高斯支配的块尾](../anisotropy/posterior.md#条件均值的短程和长程部分)有次高斯参数 $Cr$，改取历史条件均值仍成立。全格均值的方差至多 $M/(Vh)$。三项各在 $M/6$ 处估计，得待补比例至多
$$
        C[p_0/(r M^2)+\exp(-c M^2/r)]+o_V(1)
                        \lesssim z+o_V(1)
$$
因为 $c_2$ 可以选得充分小。这证明 (3)。

## 方差与积分

由[扫描方差 (2)](order.md#一遍扫描)得任意 $|t_i|\le1$ 满足
$$
    V^{-1}\operatorname{Var}\sum_i t_i x_i
      \lesssim (p_0 M^2)^{-1}+h^{-2/3} z+o_V(1)
      \lesssim h^{-1/3} M^{-3}\ell+o_V(1).
$$
按同文 (1) 对原自旋作条件 Jensen。一次项的系数模至多 $C h$，用[纵横比较](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)及横向行和 $M/h$，其方差除体积至多 $C hM$。恒定 $\gamma$ 与体积和场无关。按匹配求和得 (1) 首式，再写 $h^{-1/3}M^{-2}\ell=h^{-5/9} z^{2/3}\ell$ 即得次式。

最后 $p_{hh}\le M/h$，协方差 Cauchy 给 (2) 首行。在正场紧区间积分后送体积极限，再降场至零，能量的撤场误差至多 $C h^{2/9}$。这里正场一阶导数在体极限存在，可直接用有限图两种二阶导数的一致界。撤场后梯度一致收敛，故给出零场压强梯度。对两组耦合取 $h_*=\max\{h,|\mathbf J-\mathbf J'|^{9/8}\}$，先在此场上用 (1) 的 $h_*^{-2/3}$ 界及 Cauchy，再用首行积分回到 $h$，总费用至多 $C|\mathbf J-\mathbf J'|^{1/4}$。大温差可直接用有界性。
