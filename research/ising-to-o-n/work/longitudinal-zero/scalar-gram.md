# 剩一根实轴时全纯角流的四点检验

[棋盘端场](checkerboard.md)把两个端源放在同一个格点色上。给定三维子空间外的部分后，取一根无场复轴和一根有场实轴。它们不再对称，下面只在无场复轴作全纯投影。角流的远处交量可精确写成有场实轴模型上的四项。这里只需原图上的真实概率和圆盘中单项式的正交性。

## 真实三分量图和次数

取有限二分图 $\mathcal A\sqcup\mathcal B$，耦合 $J_{ij}=2b_{ij}\ge0$，自旋 $(T,U,Z)\in S^2$。取 $h_iT_i$ 为外场，$h=l+r$，$l,r\ge0$ 不交支撑，且都支在 $\mathcal B$。记
$$
             K_{ij}=\mathbb E U_iU_j,\qquad \gamma=l^\top K r .
$$
令 $x_i=U_i+\mathrm i Z_i$ 于 $\mathcal B$，另一侧取其共轭，$t_i=1-T_i^2=|x_i|^2$。写
$$
    E(x)=\exp\left(\sum_{\{i,j\}} b_{ij} x_i x_j\right)=\sum_p a_p x^p,
    \qquad
    d\eta(T)=
       \exp\left(\sum_{\{i,j\}} J_{ij}T_iT_j+\sum_i h_i T_i\right)
                                  \prod_i \frac{dT_i}2 .
$$
全图测度在 $d\eta$ 和独立圆周角概率上乘 $|E|^2$ 再归一。记
$$
 B'_p=\int\prod_i \frac{t_i^{p_i}}{p_i!}\,d\eta,\qquad
 B_p=p!\,B'_p,\qquad
 \mathcal Z=\sum_p a_p^2 B_p,\qquad
       \mu_p=(B'_p)^{-1}\prod_i\frac{t_i^{p_i}}{p_i!}\,\eta .
$$
$p!=\prod_i p_i!$。$\mu_p$ 只是一张各点有不同单点权的实标量图。以 $\langle\cdot\rangle_p$ 表示其期望，置
$$
 m_i(p)=\langle T_i\rangle_p,\quad
 \tau_i(p)=B'_{p+e_i}/B'_p,\quad
             \rho_i=\mathbb E T_i=\sum_p \frac{a_p^2 B_p}{\mathcal Z}m_i(p).
$$
在 $\mu_p$ 中对 $t_i^{p_i+1}$ 用 $T_i$ 分部积分便得
$$
       m_i(p)=\tau_i(p)\bigg(\tfrac12 h_i+
                          \sum_k b_{ik}m_k(p+e_i)\bigg).             \tag{1}
$$

给定绝对值后符号为非负场 Ising，故 $0\le m_i(p)\le1$，并且 $m_i(p)$ 随任一次数不增。确实绝对值的单点权以外，密度是给定绝对值的 Ising 配分。其对数不同点混合偏导非负，因为是各边、场的系数对绝对值的混合偏导乘相应非负均值，加上系数一阶导数乘两读数的非负协方差。这里均用铁磁 Ising 的两条 Griffiths 不等式。故该绝对值律满足 FKG。给定绝对值时 $T_i$ 的均值随全部绝对值不减，同样由这两条不等式得到。增加次数对应乘上 $t_j$，故得到所需单调性。

## 一组向量

在单项式模方 $B_p$ 的全纯 Hilbert 空间上工作，记 $M_i$ 为乘 $x_i$，
$$
       D_i=\partial_i-\sum_k b_{ik} M_k,\qquad
       V_i=\sum_p a_p m_i(p) x^p,\qquad X_i=2 D_i^* V_i\quad(i\in\mathcal B).
$$
指数级数的阶乘尾和 (1) 保证以下系数内积均收敛。在次数 $P$ 上，
$$
 \frac{X_i(P)}2=
 a_{P-e_i}\frac{B'_{P-e_i}}{B'_P}m_i(P-e_i)
   -\sum_{k\in\mathcal A}b_{ik}(P_k+1)a_{P+e_k}
                           \frac{B'_{P+e_k}}{B'_P}m_i(P+e_k).        \tag{2}
$$
负次数整项视为零。第一项中的配分比乘磁化由 (1) 等于 $h_i/2+\sum_k b_{ik}m_k(P)$。第二项中 $(P_k+1)a_{P+e_k}=\sum_j b_{kj}a_{P-e_j}$，而 $h_k=0$。故
$$
          \sum_{i\in\mathcal B} X_i=(h\cdot x)E .
$$
上述 $D_i^*V_i$ 也可以先按 (2) 定义，测试有限次多项式再闭包，第一项用 (1) 估计，第二项用 $\tau_k(P)\le(P_k+1)^{-1}$。由此各向量内积均可逐项使用。

对 $f$ 在 $l,r$ 支撑分别为零和一，记 $G_{ij}=\mathcal Z^{-1}\langle X_i,X_j\rangle$，$i,j\in\mathcal B$。则
$$
           \boxed{\qquad
              2\gamma\le -\tfrac12\sum_{i,j\in\mathcal B}
                                         (f_i-f_j)^2 G_{ij}.
                 \qquad}                                             \tag{3}
$$
事实上 $D_i((r\cdot x)E)=r_i E$，故
$\langle X_i,(r\cdot x)E\rangle/\mathcal Z=2r_i\rho_i$，把 $r$ 改成 $h$ 给出 $G$ 的行和。又
$\|(r\cdot x)E\|^2/\mathcal Z=2r^\top K r$，而 $\rho=K h$。展开
$\|\sum f_i X_i-(r\cdot x)E\|^2\ge0$ 即证。这里只需总场的一种速度，不需分辨来自左右的条件响应。

## 两个不同点

对 $i\ne j$ 在两颗星上分别取 $k\sim i,\ d\sim j$。只取 $a_{p-e_k}a_{p-e_d}>0$ 的次数表。取 $\alpha=e_i,-e_k$，$\delta=e_j,-e_d$，写
$$
 \begin{aligned}
   H_{ij}(p;\alpha,\delta)
       &=\frac{B'_{p+\alpha}B'_{p+\delta}}
                      {B'_p B'_{p+\alpha+\delta}}\,
             m_i(p+\delta)m_j(p+\alpha),\\
   F_{ij;kd}(p)
       &= H_{ij}(p;e_i,e_j)-H_{ij}(p;e_i,-e_d)\\
       &\qquad-H_{ij}(p;-e_k,e_j)+H_{ij}(p;-e_k,-e_d).
 \end{aligned}
$$
在最后一项且 $k=d$ 时，将该项另乘 $(p_k-1)/p_k$；若 $p_k=1$，直接取零。则
$$
      \boxed{\qquad
       G_{ij}=\frac4{\mathcal Z}\sum_{p,k,d}
         B_p b_{ik} b_{jd} a_{p-e_k}a_{p-e_d}\,F_{ij;kd}(p) .
         \qquad}                                                     \tag{4}
$$
证明将 (2) 的两式相乘，先后取 $P=p+\alpha+\delta$。选第一项时，$P_i$ 的阶乘留下一个 $p_i+1$，与
$(p_i+1)a_{p+e_i}=\sum_k b_{ik}a_{p-e_k}$ 相配。选第二项时，$P_k+1=p_k$ 抵消 $p_k!$ 的一阶降低。两处都取第二项且 $k=d$ 时，留下 $(p_k-1)^2/[p_k(p_k-1)]$，这正是上面的例外因子。

当 $k\ne d$ 时，用
$$
   u_+=t_i,\qquad u_-=t_k^{-1},\qquad v_+=t_j,\qquad v_-=t_d^{-1}.
$$
以 $\alpha_\pm,\delta_\pm$ 表示相应次数变化，(4) 中各交比可直接写成
$$
      H_{ij}(p;\alpha_\sigma,\delta_\pi)
          =\frac{\langle T_i v_\pi\rangle_p\,
                      \langle T_j u_\sigma\rangle_p}
                  {\langle u_\sigma v_\pi\rangle_p}.
$$
所有分母严格正，倒数由 $p_k,p_d\ge1$ 保证可积。特别有
$$
 \boxed{\begin{aligned}
  F_{ij;kd}(p)
    ={}&[m_i(p-e_d)-m_i(p+e_j)]\,[m_j(p-e_k)-m_j(p+e_i)]\\
     &-\sum_{\sigma,\pi=\pm}
     \frac{|\operatorname{Cov}_p(u_\sigma,v_\pi)|}
          {\langle u_\sigma v_\pi\rangle_p}
             m_i(p+\delta_\pi)m_j(p+\alpha_\sigma).
 \end{aligned}}                                                      \tag{5}
$$
第一行非负。第二行的四项同时取了负号，这是因为
$\langle u\rangle\langle v\rangle/\langle uv\rangle
=1-\operatorname{Cov}(u,v)/\langle uv\rangle$，而 FKG 使同向变化的协方差非负，反向变化的非正。可先截断两个倒数再通过单调收敛。

## 只保留远处的负部

设每点度和各边原始强度 $J^0$ 有固定上界，当前 $J_{ij}=\lambda_i\lambda_j J_{ij}^0$，$0<\lambda_i\le1$。在变化带的两步邻域，场强有固定上界。对于相距至多二的不同 $i,j\in\mathcal B$，只要其中一点在该带且两点间有共同邻点，就有
$$
                      (-G_{ij})_+\le C\lambda_i\lambda_j
                                               (\rho_i+\rho_j).
                                                                    \tag{6}
$$
确实 (4) 的第一个和最后一个 $H$ 非负。对 $H(p;e_i,-e_d)$，交比是
$\langle t_i\rangle_p\langle t_d^{-1}\rangle_p/\langle t_i t_d^{-1}\rangle_p$。
给定 $i$ 外的变量，$t_i$ 的均值有统一正下界，因为即使在 $p_i=0$ 时也由有界邻场得到，而增大 $p_i$ 只会增大该均值。所以交比有固定上界。磁化因子至多为 $m_j(p+e_i)\le m_j(p)$。在 (4) 中用
$2a_{p-e_k}a_{p-e_d}\le a_{p-e_k}^2+a_{p-e_d}^2$，并用 $B_{p+e_k}\le B_p,\ m_j(p+e_k)\le m_j(p)$，便由次数平均得到 $C\lambda_i\lambda_j\rho_j$。另一个混合项交换 $i,j$。上界实际不要求距离近，但只有近邻项数有固定上界。

回到[棋盘端场 (4)](checkerboard.md#取样)。给定三维子空间 $T,U,Z$ 外的分量，剩余半径为 $\lambda_i$，将三分量归一到单位球后使用上述各式，条件端场也各乘 $\lambda_i$。以横线表示对环境平均，$\overline\gamma=\Gamma$，$\overline{\lambda_i\rho_i}$ 正是原模型的 $T$ 磁化。取 $f$ 只在中间带变化、带的两侧各留两层、斜率至多 $C/n$。由 (6) 和 (3)，若固定中心异常，则
$$
   4\Gamma-o(\Gamma)\le
        -\overline{\sum_{\substack{i,j\in\mathcal B\\
                                \operatorname{dist}(i,j)>2}}
                                     (f_i-f_j)^2 G_{ij}} .            \tag{7}
$$
此处 $\operatorname{dist}$ 是原图距离。同样可取 $0\le f\le1$。右端由 (4)、(5) 全部写成单实轴概率的响应和协方差，第一行响应的乘积起抵消作用。这里径向协方差是同一张 $\mu_p$ 上不同点的读数，不能据角频率平均独立地删去；目前未将 (7) 的右端估为 $o(\Gamma)$。
