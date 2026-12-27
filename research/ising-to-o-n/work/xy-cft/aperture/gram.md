# 任意外场的逐次数磁矩阵与径向双路

**有限图推导，待复核。** 承接[任意外角的径向输运](../../lee/phase/exterior.md)。那里指出未经修正的直接回返总权可以指数大。这里给出每个径向次数上的正半定磁矩阵，保留全部有号场，并把到达边界前的直接项和终端余项放到同一 Hilbert 空间中。

## 正定化和系数

取有限点集 $V$，实对称矩阵 $J$，零对角，非对角非负，每点有任意二维实向量场 $h_i$。选 $\lambda\ge0$ 使 $J+\lambda I$ 正定，例如取严格大于最大行和。令 $A=(J+\lambda I)/2$。记 $p_i\ge0$ 为各点的削弱，$t_i=p_i^2$。用乘积 Haar 概率积分，取
$$
 Z(t)=\int\exp\left(\sum_{i,j} A_{ij}p_i p_j s_i\cdot s_j
                             +\sum_i p_i h_i\cdot s_i\right)ds .
$$
自环为常数 $\lambda\sum_i t_i/2$，不改变归一后的磁矩。取
$$
    K_{ij}(t)=Z(t)p_i p_j E_t(s_i\cdot s_j),\qquad
    B_i(t)=Z(t)p_i E_t s_i .
$$
三个整函数在 $t^n=\prod_i t_i^{n_i}$ 处的系数记为 $c_n,M_{ij}^n,b_i^n$，负次数系数约定为零。整性也可直接由对每个 $p_i$ 分别为偶的整函数得到。则
$$
    \boxed{\qquad c_n>0,\qquad M^n\succeq0,\qquad
           M^n_{ii}=c_{n-e_i},\qquad
           \left|\sum_i f_i b_i^n\right|^2
                 \le c_n f^{\mathsf T}M^n f .
           \qquad}                                                 \tag{1}
$$
这里 $f$ 是任意实点表。特别 $(p,i),(q,j)$ 上取值 $K_{ij}((p q)^2)$ 的核正半定，$p q$ 逐点相乘。最后一句是各次数的 Gram 求和，并未对 $K/Z$ 断言此性质。

令 $G_i$ 为二维中心高斯向量，两个分量各是一份独立的协方差 $J+\lambda I$ 的高斯表，$\zeta_i=h_i+G_i$。则
$$
 Z(t)=E_G\prod_i I_0(p_i|\zeta_i|),\qquad
     a_n=\prod_i\frac{(|\zeta_i|^2/4)^{n_i}}{(n_i!)^2},
       \qquad r_i(n)=\frac{2n_i\zeta_i}{|\zeta_i|^2}.
$$
分母为零时可任取零。由 $I_0$ 的幂级数，
$$
      c_n=E_G a_n,\qquad b_i^n=E_G a_n r_i,\qquad
                       M^n_{ij}=E_G a_n r_i\cdot r_j .             \tag{2}
$$
异点项是对 $h_i,h_j$ 分别求导，同点项由 $a_n|r_i|^2=a_{n-e_i}$ 及 $K_{ii}=t_i Z$。这给 (1)，并说明无论 $h$ 沿边界如何交错，所用自环只取决于普通图。取系数与高斯积分交换可在任意固定复紧集上用 $e^{C\sum|\zeta_i|}$ 乘固定次数多项式控制。

## 降一次数

有精确关系
$$
      n_i M_{ij}^n
       =\delta_{ij} c_{n-e_i}
          +\sum_k A_{ik} M_{kj}^{n-e_i}
          +\frac12 h_i\cdot b_j^{n-e_i}.                          \tag{3}
$$
确实，按[局部终止的径向分部积分](../../lee/phase/exterior.md#直接回返与端子矩阵的符号)，
$$
       \partial_{t_i} K_{ij}
          =\delta_{ij} Z+\sum_k A_{ik}K_{kj}
                                +\tfrac12 h_i\cdot B_j .
$$
当 $i=j$，直接对 $t_i Z$ 微分得到相同式子。自环的导数恰产生 $A_{ii}K_{ij}$。故取系数给 (3)。

取概率 $\pi(n)=c_n/Z(\mathbf1)$。令 $v_a$ 为表 $a_j(n)$ 在实 Hilbert 空间中的向量，内积给为
$$
              (v_a,v_b)=\frac1{Z(\mathbf1)}
                       \sum_n a(n)^{\mathsf T} M^n b(n).
$$
按 (1) 商去零范数再完备。这里表的下标 $a,b$ 与 (2) 的标量、向量无关。常数表 $a(n)=f$ 时 $\|v_f\|^2=E_{\mathbf1}|\sum_i f_i s_i|^2$。

令 $U\subset V$，$h$ 在 $U$ 恒零。对 $U$ 支撑的表 $u_i(n)$，定义
$$
       (Du)_j(n)=n_j u_j(n)-\sum_i A_{ij}u_i(n+e_i),\qquad
                     u_i^+(n)=u_i(n+e_i).
$$
则对任意表 $b$，
$$
 \boxed{\begin{aligned}
 (v_{Du},v_b)
  &= E_\pi\sum_{i\in U}u_i^+(n)b_i(n+e_i)\\
  &\quad+\frac1{Z(\mathbf1)}\sum_{n,i,k,j}
               A_{ik} u_i^+(n) M_{kj}^n
                         [b_j(n+e_i)-b_j(n)] .
 \end{aligned}}                                                    \tag{4}
$$
这里只要求涉及的和绝对收敛，对所有多项式增长的表都成立。将定义中第一项用 (3) 展开，把 $n-e_i$ 重命名为 $n$，第二项直接相减。特别 $b$ 为常数表时余项完全为零。

## 到达边界以前

取 $f\ge0$ 支于 $U$。对 $i\in U,n_i\ge1$ 解
$$
             n_i u_i(n)= f_i+\sum_{k\in U} A_{ik}u_k(n+e_k).       \tag{5}
$$
其它 $u_i(n)$ 置零。此处取反复代入所得的非负解。从 $i=i_0$ 到 $i_l$ 的一条 $U$ 内路径给一项，分子为 $f_{i_l}$ 乘全部 $A$ 键，分母是 $n_i$ 再乘
$\prod_{r=1}^l(n_{i_r}+\#\{1\le a\le r:i_a=i_r\})$。允许自环。故对固定有限图，按各点到达次数的阶乘求和，有一致于 $n$ 的有限上界。$u_i^+(n)$ 对 $n$ 逐点递减。
记
$$
       R_j(n)=\mathbf1_{j\notin U}\sum_{i\in U}A_{ij}u_i^+(n),
             \qquad L_\xi(f)=E_\pi\sum_{i\in U} f_i u_i^+(n) .
$$
$R$ 只支于外沿，且逐点递减。虽然在 $n_j=0$ 时 $Du$ 的第 $j$ 分量可与 $f_j-R_j$ 不同，(1) 说明这一行列对 Gram 恒为零。故
$$
       v_f=v_{Du}+v_R,\qquad
       (v_{Du},v_f)=L_\xi(f),\qquad
       \|v_{Du}\|^2=L_\xi(f)+\mathcal E ,
$$
其中最后一项由 (4) 精确给出
$$
   \mathcal E=
      \frac1{Z(\mathbf1)}
      \sum_{n,\,i\in U,\,k\in V,\,j\notin U}
             A_{ik}u_i^+(n)M_{kj}^n [R_j(n)-R_j(n+e_i)] .          \tag{6}
$$
亦可先按 (3) 求和，
$\sum_k A_{ik}M_{kj}^n=(n_i+1)M_{ij}^{n+e_i}$，因 $i\in U,j\notin U$。将 (4) 用在 $b=f-R$ 即得，无需微分 $n_j=0$ 上的人为规定。于是若 $f\ne0$，有
$$
  \boxed{\qquad E_{\mathbf1}|\sum_i f_i s_i|^2
        \ge\frac{L_\xi(f)^2}{L_\xi(f)+\mathcal E}
        \ge L_\xi(f)-\mathcal E .\qquad}                           \tag{7}
$$
第一步是 Cauchy，分母严格正因 $L_\xi(f)>0$。第二步的余项为 $\mathcal E^2/(L_\xi(f)+\mathcal E)$。这里没有把 $M_{ij}^n$ 每项判为非负。

## 直接项与交叠项

对 (5) 的路径，令 $l_z$ 为整条路中 $z$ 出现的次数，包括起点、终点和所有自环带来的重复。则在 $u_i^+(n)$ 中，逆分母是
$$
 \prod_z\frac{n_z!}{(n_z+l_z)!}
      =\int t^n \rho_l(dt),\qquad
 \rho_l=\bigotimes_z
   \begin{cases}
        \delta_1,&l_z=0,\\
        (1-t_z)^{l_z-1}dt_z/(l_z-1)!,&l_z\ge1,\quad 0\le t_z\le1 .
   \end{cases}
$$
故有正有限测度 $\mu_i$，使 $u_i^+(n)=\int t^n\mu_i(dt)$。令
$\nu_j=\mathbf1_{j\notin U}\sum_i A_{ij}\mu_i$，则 $R_j(n)=\int s^n\nu_j(ds)$。得到
$$
 \begin{aligned}
      L_\xi(f)&=\sum_{i\in U}f_i\int \frac{Z(t)}{Z(\mathbf1)}\mu_i(dt),\\
      \mathcal E&=\sum_{i\in U,\,k\in V,\,j\notin U}
              A_{ik}\int (1-s_i)
                    \frac{K_{kj}(ts)}{Z(\mathbf1)}
                                     \mu_i(dt)\nu_j(ds).
 \end{aligned}                                                       \tag{8}
$$
这给交叠的实际含义。第二条路由外沿 $j$ 接入后，若它不访问第一条路的起点 $i$，就有 $s_i=1$。所有积分交换均可用 (1) 和固定图中两族测度的有限性。虽然两条路的起点分处 $U$ 和外沿，两条路的另一端都在原始测试 $f$ 上。

记 $G_0$ 为原图无场点积，$m_H(i)$ 为硬钉 $H=V\setminus U$ 到同一方向的真实磁化。则
$$
              L_\xi(f)\ge f^{\mathsf T}G_0 f
                                   -\left(\sum_i f_i m_H(i)\right)^2 . \tag{9}
$$
确实，(8) 中的 $t$ 在 $H$ 上恒为一。[相位 Rayleigh 比较](../../lee/phase/rayleigh.md#任意偏移的比较)给其配分比在 $h$ 全对齐时最小，因为只对 $U$ 触及的普通键做削弱，自环比相同。再按 Ginibre 将 $H$ 的非负场提高到无穷，只会进一步减小此比。现在内点的径向方程给
$$
       f^{\mathsf T}G_H f=
          L_H(f)+\sum_{j\in H}\int
            \frac{Z_H(s)}{Z_H(\mathbf1)}
                    \left(\sum_k f_k \sqrt{s_k}\,m_H(k;s)\right)
                                                  \nu_j(ds).
$$
这里下标 $H$ 表直接固定硬角，$m_H(k;s)$ 为削弱后磁化。为核对上式，对内点 $i$ 从 $0$ 至当前 $t_i$ 积分 $\partial_{t_i}K_{ik}$，遇 $\delta_{ik}Z$ 即终止，否则用 $A_{ij}$ 接下一点 $j$。首次进入 $H$ 后保留其硬角表达式。重复在同一点作降序积分，余下最后一次坐标的测度正是 $\rho_l$。未停余项由各点访问阶乘消去。以相同办法对 $\sqrt{t_i}m_H(i;t)Z_H(t)$ 积分，没有局部对角终止项，故
$$
                \sum_{j\in H}\int
                     \frac{Z_H(s)}{Z_H(\mathbf1)}\nu_j(ds)
                                    =\sum_i f_i m_H(i).
$$
$Z_H$ 仍包含自环。用 $m_H(k;s)\le m_H(k)$ 和 $G_H\ge G_0$ 的逐项比较得 (9)。

因此若测试是[内盒归一磁窗](../column/test.md)，硬端距离为 $K$ 倍盒宽，(9) 第二项为 $O(K^{-2\alpha})$。在此几何，(7) 给磁二次矩亏损的一条充分条件，只须将 (8) 第二项一致上盖为 $o_K(1)$。或者保留 (7) 的分式，在 $L_\xi(f)$ 很大时允许更大的交叠费用。后续的[交叠障碍 (1)](../column/crowd.md#结论)表明，在完整大盒和距边界有固定比例间隙的非负测试上，即使无场也可使这一试探向量的交叠误差按伸展指数增长。因此该充分条件不能作统一结论。前面的 Gram 和降次恒等式仍适用于其它试探向量。
