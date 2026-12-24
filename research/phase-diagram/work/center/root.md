# 全部两维投影半径的平方根的二次输运

**研究推导，待复核。** 本页对[投影长度的度量](metric.md)增加两个方向的估计。一是要读的两维投影可以只有两个坐标。二是其中一个平面可以包含用来加场的隐轴。

## 结论

沿用[有限图设定](metric.md)的 $s_i=(z_i,T_i)$、$t_i=|T_i|$、$h$、$\rho$ 与常数约定。取 $N\ge5$，把所有坐标拆成 $m=\lfloor N/2\rfloor$ 个平面及至多一个剩余坐标 $Z$。令最后一个平面包含隐轴 $T$。记各点的第 $k$ 个平面半径为 $r_{ik}$，定义
$$
           y_i=(\sqrt{r_{i1}},\ldots,\sqrt{r_{im}},Z_i)
$$
（偶数 $N$ 去掉末项）。它只读 $z_i$。对任意 $\lambda$ 有
$$
           \inf_{\lambda,\rho\ \text{的耦合}}
                       \mathbb E\sum_i|y_i-y_i'|^2
                   \le \frac{C}{h}D(\lambda\Vert\rho).              \tag{1}
$$
若两份律直接给在 $y$ 上，右侧用两份推前后的相对熵也成立，只须用 $\rho$ 的条件核提升。

在零场三维周期立方体，取 $\mu$ 为真实零场 $y$ 律，$V$ 为体积。假设 $\beta$ 固定且 $M_\beta(h)\le C h^\alpha$，$\theta=\alpha/(1+\alpha)$。若 $\lambda$ 只在 $y$ 上给出，$D(\lambda\Vert\mu)\le C V u^2$，$0<u\le1$，则通常欧氏二次输运距离满足
$$
              \limsup_{V\to\infty} V^{-1} W_2^2(\lambda,\mu)
                    \le C' u^{2\theta}.                              \tag{2}
$$
同样可用一般长方周期图，各边都趋于无穷即可。因为 $y$ 对 $T$ 反号不变，将 $\lambda$ 按零场条件核提升得到的自旋律有 $\sum_i \lambda T_i=0$。所以它对正场真实律的熵除以体积至多 $Cu^2+C h^{1+\alpha}+o_V(1)$，原零场律也有同样界。取 $h=u^{2/(1+\alpha)}$，用 (1) 及三角不等式。

## 两处小半径

以下 $\rho_B$ 是[原证明](metric.md#单点-hardy-估计)中单点振幅至多一的扰动律，其余量 $m_i,M_{ii},b_i$ 是该页 (2) 的条件符号读数。设 $u$ 为一个不含隐轴的两维投影的长度，$\omega$ 是任一光滑标量测试。需证
$$
 h\,\mathbb E_B m_i(t_i^{-2}+u^{-1}+t_i^2u^{-3/2})\omega^2
   \le C\,\mathbb E_B
          \left[h m_i\omega^2+M_{ii}|\nabla_{z_i}\omega|^2\right].     \tag{3}
$$
给定 $z_{-i}$ 时单点密度与 $(1-|z_i|^2)^{-1/2}$ 一致可比，且
$$
           m_i\asymp t_i^2 b_i,\qquad M_{ii}\ge c h t_i^4 b_i .
$$
故只须对单个球上体积证明
$$
 \int(t^{-2}+u^{-1}+t^2 u^{-3/2})\omega^2 t\,dz
           \le C\int(\omega^2+t^2|\nabla\omega|^2)t\,dz ,
              \qquad t=\sqrt{1-|z|^2}.
$$

对第一项，只需考虑 $t\le1/2$，作径向截断使测试在 $t\ge3/4$ 为零。固定方向以 $t$ 为变量，此区间 $dz$ 的径向部分与 $t\,dt$ 可比，$t^2|\nabla\omega|^2\ge c|\partial_t\omega|^2$。所需
$\int\omega^2 dt\le4\int t^2|\partial_t\omega|^2dt$
由对 $t$ 分部积分后作 Cauchy 得到，截断项由无导数项支付。
其余两项固定两维投影以外的可见坐标，令剩余圆盘半径为 $R$。在 $u\ge R/2$ 时，这两项都不超过 $C R^{-2}\le C t^{-2}$。在其余部分，把投影变量写为 $R x$，有 $t\asymp R$。对 $\gamma=1,3/2$ 都有
$$
    \int_{|x|\le1/2}|x|^{-\gamma}\omega^2\,dx
       \le C\left[\ell^{-\gamma}\int_{|x|\le3/4}\omega^2\,dx
               +\ell^{2-\gamma}\int_{|x|\le3/4}|\nabla_x\omega|^2\,dx\right],
                       \qquad 0<\ell\le1 .
$$
当 $\ell=1$ 时，权属于 $L^{6/5}$，用二维圆盘到 $L^{12}$ 的 Sobolev 嵌入。一般 $\ell$ 在 $|x|\le\ell/2$ 上缩放前式，其余位置用点态界。对 $u^{-1}$ 项，乘 $R^{-1}$ 并取 $\gamma=1,\ell=R$，两个系数分别成为 $R^{-2}$ 与一。对 $t^2u^{-3/2}$ 项只需 $\gamma=3/2,\ell=1$，外面的因子为 $O(R^{1/2})$。用 $|\nabla_x\omega|^2\le R^2|\nabla_z\omega|^2$ 还原，无导数多余项由已证的 $t^{-2}$ 项支付。这就证明 (3)。

## 带扰动的测试

将任一半径的平方根改成 $(r^2+\delta^2)^{1/4}$，$0<\delta<1$。所得记录记为 $\Phi(z)$。在任一普通投影上，对应分量的一阶和二阶导数界为 $C u^{-1/2}$ 和 $C u^{-3/2}$。含隐轴的一项，$r^2$ 等于一减去其余轴平方和，故相应界为 $C t^{-3/2}$ 和 $C t^{-7/2}$。末余轴若有则是线性函数。置
$$
       W_i=1+t_i^{-2}
                +\sum_{k<m}(r_{ik}^{-1}+t_i^2 r_{ik}^{-3/2}) .
$$
因为 $m_i\le C t_i^2$，逐项有
$$
          m_i(\|\Phi'_i\|^2+\|\Phi''_i\|)\le C W_i .
$$
特别地，含隐轴的一项二阶导数乘上 $m_i$ 后只需 $C t_i^{-3/2}$。

依[记录空间的非线性扰动](metric.md#非线性记录的方差)，在 $\sqrt h\,\Phi$ 记录上取 $U$ 满足 $\|U''\|\le2$，每点一阶导数至多 $C_0\sqrt h$，用 $B=a U$ 作扰动。由记录的有界性，$a$ 充分小时单点振幅至多一。该页的两份 Gram 矩阵估计给出平方恒等式的附加项至多
$$
          C a h\,\mathbb E_B\sum_i m_i W_i |w_i|^2 .
$$
由 (3) 吸收后，对 $w_i=\partial_i\psi$ 得
$$
          h\,\mathbb E_B\sum_i m_i W_i |w_i|^2
               \le C\|\mathcal L_B\psi\|_2^2.
$$
分部配对时，给第一因子权 $h m_i W_i$，另一因子只出现 $m_i\|\Phi'_i\|^2/W_i\le C$。因此
$$
      \operatorname{Var}_{\rho_B}G(\sqrt h\,\Phi)
                  \le C\,\mathbb E_B|\nabla G(\sqrt h\,\Phi)|^2 .
$$
其余的像稠密性、最优输运势及一阶光滑逼近都直接用[从方差到输运](metric.md#从方差到输运)。所得二次输运界与 $\delta$ 无关，令其趋零，记录一致收敛，得到 (1)。
