# 无色自乘中的磁平方和及其单点投影

**研究推导，待复核。** 三维最近邻，固定有限 $N\ge3$，在[周期磁化率端点](../../continuity/endpoint.md#定理) $\beta_*$ 先取偶周期图热力学极限。用[连续圈表](../coloring/limit.md)的 W、可积二荷纪录及共同子列，另取牛顿核 $G(x)=1/|x|$。令 $m_R=R^3 b_R$。与[无余核时的公式](../coloring/square.md)相比，本页允许任意 $K_0=K-2\alpha^2G^2$。

用[单点分拆](site.md)及[两点读数](transfer.md)的 $p_i,B_{ij}$。令 $v$ 是实光滑紧支窗，$\eta$ 是支于单位球的非负对称光滑近似单位母窗，$C_\eta=\int(\eta*\eta)G$。取

$$
 \begin{aligned}
   L_{\gamma,R}&=m_R^{-1}\sum_i T_i^\gamma\delta_{i/R},\\
   \mathcal B_r(U,V)&=\frac{r}{2\alpha C_\eta}
                \int v(x)(\eta_r*U)(x)(\eta_r*V)(x)\,dx,\\
   S_{R,r}&=\sum_\gamma\mathcal B_r(L_{\gamma,R},L_{\gamma,R})\\
       &=\frac{r}{2\alpha C_\eta m_R^2}
                  \sum_{ij}B_{ij}\int v(x)\eta_r(x-i/R)\eta_r(x-j/R)\,dx .
 \end{aligned}
$$

记 $\dot S$ 为中心化，$\mathscr A$ 是全部中心化单点函数 $F_i(p_i)$ 张成的闭线性空间，$\Pi_{\mathscr A}$ 为正交投影。允许使用全格各点。

## 两个尺度

若 $m_R=R^{2+o(1)}$，则在同一列有

$$
 \boxed{\qquad
       \sup_{1/(3R)\le r\le1}\|\Pi_{\mathscr A}\dot S_{R,r}\|_2
                 \le C_v R^{7/2}/m_R^2=o(1),
       \qquad \|\dot S_{R,1/(3R)}\|_2=o(1).
       \qquad}                                                      \tag{1}
$$

这里仅需二点红外界和 $m_R$ 的增长，不用 W。相反，先固定 $r$ 取格距极限，记 $\dot S_r$ 为用连续圈表所得的相同读数。可将独立染色得到的对角无迹张量与磁场按[已知共同律](../frequency/residual.md#等式)耦合。对任何这样的耦合，

$$
 \boxed{\quad
       \dot S_r=H(v)+W_r+\varepsilon_r,\qquad
       H(v)=\frac\alpha2\sum_{a=1}^N\int v{:X_a^2:},
       \qquad \|\varepsilon_r\|_2^2\le C_v r .
       \quad}                                                       \tag{2}
$$

$W_r$ 中心化，整个族只依赖剩余张量场，与全部磁场 $X$ 独立。没有要求 $\|W_r\|_2$ 对 $r\downarrow0$ 有界。特别有

$$
 \begin{aligned}
   \|\mathbb E[\dot S_r\mid X]-H(v)\|_2&\le C_v\sqrt r,\\
   \liminf_{r\downarrow0}\liminf_R
         \|(I-\Pi_{\mathscr A})\dot S_{R,r}\|_2^2
             &\ge \frac{N\alpha^2}2\iint v(x)G(x-y)^2v(y)\,dx\,dy .
 \end{aligned}                                                      \tag{3}
$$

第二项使用 (1) 的增长条件。对于非负非零 $v$，下界严格为正。因而微观只留同一点时的涨落与任何固定比例小窗的涨落具有不同的次序。单点统计可以任意线性组合，仍无法解释这个差额。

## 所有单点函数的投影

[精确算子](site.md#抽样算子的各次特征值)还给 (3) 号单点方差界的反向。为区分编号，写成

$$
       \left\|\sum_i F_i(p_i)\right\|_2^2
              \ge c_N\sum_i\|F_i\|_{L^2(\nu_\theta)}^2
                       \qquad (\mathbb E_{\nu_\theta}F_i=0).          \tag{4}
$$

先限有限支撑。按单点正交多项式空间选取标准正交基，每根非常数基向量的空间协方差矩阵都是某个 $H_{2d}$，不同基向量在任意两点均正交。$H_l$ 是球谐 $z_i^l/\sqrt{\langle |z_i|^{2l}\rangle}$ 的复协方差矩阵。给定奇格点真自旋时，各偶点独立，每点条件密度相对均匀球面律至少为 $e^{-12\beta_*}$。故每个上述球谐的条件方差至少为 $e^{-12\beta_*}$，因方差是减去任意复常数后平方范数的下确界。这给矩阵二次型对偶点系数平方和的下界，奇点同理。两侧平均得与 $l$ 无关的下界。用有限和逼近即得 (4)。

置 $\ell=rR\in[1/3,R]$。$S_{R,r}$ 中 $B_{jk}$ 的系数绝对值至多

$$
        \frac{C_v R^2}{m_R^2\ell^2}\,
          \mathbf1_{\{|j|,|k|\le C_v R,\ |j-k|\le 2\ell\}} .
$$

[一点对两点的条件式](transfer.md#任意两点)给 $\mathbb E[\dot S_{R,r}\mid p_i]=c_i(P_i-1/(\theta+1))$。用 $H_2(i,j)\le C/(1+|i-j|)^2$，

$$
 \begin{aligned}
  |c_i|&\le \frac{C_v R^2}{m_R^2\ell^2}
      \sum_{\substack{|j|,|k|\le C_v R\\|j-k|\le 2\ell}}
                  (1+|i-j|)^{-2}(1+|i-k|)^{-2}\\
       &\le \frac{C'_v R^2}{m_R^2}(1+|i|/R)^{-4}.
 \end{aligned}
$$

确实 $|i-j|\le4\ell$ 时两点各自求和只付 $C\ell$。更远时相距可比，余项至多 $C\ell^3\sum_{|y|>4\ell}(1+|y|)^{-4}\le C\ell^2$。若 $i$ 离支撑远于其直径的固定大倍数，原和还可直接用 $C_v R^3\ell^3/|i|^4$。于是 $\|c\|_{\ell^2}\le C_v R^{7/2}/m_R^2$。把 $\dot S_{R,r}$ 与任意 $\sum_i F_i(p_i)$ 配对，用 Cauchy 和 (4) 即有 (1) 首式。$\ell=1/3$ 时读数只有 $j=k$，整个中心量已经在 $\mathscr A$ 中，得次式。

## 在所有对角无迹方向取平均

对固定 $r>0$，$S_{R,r}$ 在共同子列上取到连续极限和所有固定矩。可先用有限个分离变量的连续函数逼近双点核，误差用支撑上[各圈时间平方和的高矩](../coloring/limit.md#同一份编号)控制。

在 $\{a\in\mathbb R^N:\bar a=0\}$ 上以 $N^{-1}\sum_i a_i b_i$ 为内积，选取正交归一基 $\mathcal U$。令 $D_a$ 是对角无迹张量场，用[独立颜色](../coloring/limit.md#给定颜色)写为 $\sum_\gamma a_{\xi_\gamma}L_\gamma$。有

$$
     \frac1{N-1}\sum_{a\in\mathcal U} a_i a_j
                                  =\frac{N\delta_{ij}-1}{N-1}.
$$

故 $\frac1{N-1}\sum_{a\in\mathcal U}\dot{\mathcal B}_r(D_a,D_a)$ 的同圈项正是 $\dot S_r$。不同圈项按无序编号对在给定无色表后两两正交，由[异圈二阶界 (2)](../nullcone/weight.md#单圈和异圈)得总平方范数至多 $C_v r$。有限截断到整表由同一界和固定 $r$ 的时间平方和高矩保证。

代入 $D_a=Q_a+E_a$，其中 $Q_a=\alpha\sum_i a_i{:X_i^2:}/2$。由[高斯局部平方 (2)](../coloring/square.md#高斯局部平方的误差)，纯 $Q$ 部分与 $H(v)$ 之差的平方范数至多 $C_v r$，用到 $\sum_{a\in\mathcal U} a_i^2=N-1$。交叉项均值为零，因 $E$ 独立于 $X$，且二者协方差绝对值都至多 $C G^2$，交叉项平方范数至多

$$
              C_v r^2\int_{|y|\le C_v}(r+|y|)^{-4}\,dy\le C'_v r .
$$

这是先在两乘积的各自位置作平滑再用独立性。剩下

$$
       W_r=\frac1{N-1}\sum_{a\in\mathcal U}
                                  \dot{\mathcal B}_r(E_a,E_a)
$$

即得 (2)。条件期望为二阶收缩，$\|H(v)\|_2^2$ 由 Wick 配对，遂有 (3)。若 $K_0=0$，这里的 $W_r$ 恒零，恰与无余项时的无色恢复相容。

格点上也可同时取真实磁场。先将无色圈独立均匀染色得到各点各色平方振幅，再按这些振幅抽取物理的条件符号，边缘正确，且格点对角张量确为这份染色和。任取相应共同极限都适用 (2)。例如任意固定磁窗 $f$ 和一根磁轴 $a$，有

$$
        \lim_{r\downarrow0}\lim_R
             \operatorname{Cov}(S_{R,r},X_{a,R}(f)^2)
                  =\alpha\int v(x)(G*f)(x)^2\,dx ,
$$

若对固定 $r$ 尚有不同联合聚点，上式内限可分别使用上极限和下极限。这里 $X_{a,R}(f)$ 采用 $\sqrt2/(R^3\sqrt{g_R})$ 的磁窗单位，截断可用固定高矩。这个式子保留一根磁腿的平方，不需要识别 $W_r$ 的方差。

