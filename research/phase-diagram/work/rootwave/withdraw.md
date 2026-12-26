# 只在条件圆周撤去偏移的磁化下界

研究推导，待复核。三维最近邻单位球面，固定有限 $N\ge2$ 和有序逆温。$m=m_*(\beta)>0,\ \rho=\rho_*(\beta),\ \lambda=m/\rho,\ A=m^2/\rho$。沿第一格轴给内平面 $X,Y$ 实化学势 $\mu$，同面实场 $hX$，$M(\mu,h)=\partial_h\mathcal P(\mu,h)$。取
$$
      n=N-2,\qquad h=r^2,\qquad |\mu|\le r^{1-10^{-6}},
                          \qquad b=1/30000 .
$$
则
$$
 \boxed{\quad
      M(\mu,h)\ge m+\frac{\lambda}{8\pi}
                \left[\sqrt{\lambda h}+n\sqrt{\lambda h+\mu^2}\right]
                                   - C r^{1+b}.
       \quad}                                                       \tag{1}
$$
这是[三次系数反向界](coefficient.md)要用的方向。在给定每一点的平面外记录后，条件圆周的偏移增加场导数。因此仅须下估**撤去条件偏移而仍保留真实记录律**的磁化。这样可以使用全自旋空间上的正概率。

## 正的试验律

在边长为二次幂的周期盒，记 $\nu_s$ 为无偏移真实场 $sX$ 的自旋律，$z$ 为全部平面外投影，$\lambda_s$ 为其边缘，$\nu_s^z$ 为条件圆周律。记 $\Lambda$ 为在偏移 $\mu$ 和场 $hX$ 时 $z$ 的真实边缘。它是正概率。定义
$$
       \pi_s(dz,d\theta)=\Lambda(dz)\nu_s^z(d\theta),\qquad
       m_s^z(i)=\nu_s^z X_i,\qquad
       m_s^z=V^{-1}\sum_i m_s^z(i),\qquad
       m_s^\circ=\mathbb E_\Lambda m_s^z .
$$
$\Lambda$ 在改变 $s$ 时固定。按[条件角图的纯虚偏移单调性](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)对每条齐次场腿求导，
$$
                        m_h^\circ\le M_V(\mu,h).                   \tag{2}
$$
这里 $M_V$ 为原偏移图上的每点场导数，先在有限周期使用。给定记录后，场腿耦合乘各点的平面半径，外部标签角固定为零，正是所引比较的情形。

下文的带 $O$ 或 $C$ 的体积一致估计均指固定 $r$ 后充分大周期，必要时取上极限。由[体压强的余项界 (1)](dyad.md#结论)取 $q=3-10^{-6}$，结合[记录熵 (2)](band.md#每个大块只付很小的熵)，有
$$
        m_h^\circ\le m+C r^{1-b},\qquad
        V^{-1}\mathsf D(\Lambda\Vert\lambda_h)\le C r^{3-b}.        \tag{3}
$$
$N=2$ 时记录为空，熵为零。记 $P_V(s)$ 为普通实场增压，$Z_s^z$ 为给定记录的条件角配分。对 $h/2\le s\le h$，
$$
 \begin{aligned}
  V^{-1}\mathsf D(\Lambda\Vert\lambda_s)
   &= V^{-1}\mathsf D(\Lambda\Vert\lambda_h)
       + V^{-1}\mathbb E_\Lambda\log(Z_h^z/Z_s^z)
                                       - P_V(h)+P_V(s)\\
   &\le C r^{3-b}+(h-s)m_h^\circ-P_V(h)+P_V(s)
     \le C' r^{3-b}.
 \end{aligned}
$$
用了实条件场凸性及[普通压强展开 (2)](../thermal/correction.md#结论)。此熵等于 $\mathsf D(\pi_s\Vert\nu_s)$。在此式上用 $\pm(h/4)\sum_i X_i$ 作熵测试，普通场的两条割线都是 $m+O(r)$，故
$$
    m_s^\circ=m+O(r^{1-b}),\qquad
     V^{-1}\mathsf D(\pi_h\Vert\nu_0)
       =V^{-1}\mathsf D(\Lambda\Vert\lambda_h)+h m_h^\circ-P_V(h)
       \le C r^{3-b}.                                               \tag{4}
$$
普通场和偏移场体极限对固定 $h>0$ 采用[局部收敛](biased.md#局部收敛与指数尾)及齐次压强收敛。普通割线的场区间可用凸性保证一致。

## 条件纵横协方差

以下取 $\ell\asymp r^{-0.999}$ 为二次幂，$B$ 为边长 $\ell$ 的块。记
$$
     C_z(i,j)=\operatorname{Cov}_{\nu_h^z}(X_i,X_j),\qquad
     T_z(i,j)=\nu_h^z(Y_iY_j).
$$
条件圆周的[纵横比较 (3)](budget.md#两套场腿的独立角速度)给 $0\le C_z\le T_z$ 逐项，且 $h\sum_j T_z(i,j)=m_h^z(i)\le1$。条件 Lee–Yang 乘积给
$$
                   |(m_s^z)''|\le C s^{-2} .
$$
确实每个正虚根 $a$ 给 $2s/(V(s^2+a^2))$，二阶导数模至多原项乘 $C/s^2$，再用 $m_s^z\le1$。用长度 $h r^{1/2}$ 的左割线和 (4)，得 $h (m_h^\circ)'\le C r^{1/2-b}$，撇号只微分条件场。于是
$$
         \mathbb E_\Lambda\operatorname{Var}_{\nu_h^z}(\bar X_B)
             \le \frac{C r^{1/2-b}}{h\ell^3}
             \le C r^{1.4}.                                         \tag{5}
$$
这里以整行和代替块内和，$\Lambda$ 的平移不变性给 $(m_h^\circ)'$。

对横向，取任一非恒定周期格频 $k$ 的余弦和正弦 $f$。令 $Q_z(f)$ 为条件无偏移角图中给各场腿相位速度 $f_i$ 的二次型。由[条件角二次型的双侧指数矩 (2)](fluctuation.md#给定平面外坐标后)，对 $0<t\le1$ 有
$$
      \log\mathbb E_{\lambda_h}
              \exp[-t(Q_z(f)-\mathbb E_{\lambda_h}Q_z(f))]
                          \le C t^2 h V .
$$
因为 $|f_i-f_j|\le2$，第四次差的权和由 $C hV$ 控制。对 (3) 的熵用此测试，取 $t=r^{1/2}$，得
$$
      V^{-1}\mathbb E_\Lambda Q_z(f)\ge
                V^{-1}\mathbb E_{\lambda_h}Q_z(f)-C h r^{1/2-b}.
$$
将正余弦相加后左侧为 $h m_h^\circ-h^2\widehat T^\circ(k)$，其中 $T^\circ(i-j)=\mathbb E_\Lambda T_z(i,j)$，右侧对应普通实场 $M_V(0,h),T_{h,V}$。零频由共同转角给同一比较。因此
$$
              h\widehat T^\circ(k)
                          \le h\widehat T_{h,V}(k)+C r^{1/2-b},
$$
由 (4)。与块权积分，常误差总费为 $O(r^{1/2-b}/(h\ell^3))$。用[块谱估计 (1)](aperture.md#小窗平均的偏移谱上界与正交块平方)的无偏移式，得
$$
           \mathbb E_{\pi_h}|\bar Y_B|^2
                 \le c_\Box A/\ell-\frac{A}{4\pi}\sqrt{\lambda h}
                                      +O(r^{1.0005}).               \tag{6}
$$
$N=2$ 时所需无偏移式直接来自同一普通横向谱及其积分，$T^\circ$ 也就是普通横向核。

## 剩余轴与长度平方

由[偏移图的正交块上界 (1)](aperture.md)，
$$
            \mathbb E_\Lambda |\bar z_B|^2
                \le n\left[\frac{c_\Box A}{\ell}
                                -\frac{A}{4\pi}\sqrt{\lambda h+\mu^2}\right]
                                      +O(r^{1.0005}).               \tag{7}
$$
还需粗四阶界 $\mathbb E_\Lambda |\bar z_B|^4\le C(h\ell^3)^{-2}$。对一根正交轴 $U$，加局部源 $t h\sum_B U_i$。沿 $|t|\le c$ 的复圆盘由[定向作用的锥管](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)无零点，对数增量实部至多 $c h\ell^3$，因记录律为正。故每个固定阶累积量至多 $C_j h\ell^3$，而一次项为零。二阶与四阶合用即得，因 $h\ell^3\to\infty$。

写 $v_B=\nu_h^z\bar X_B\ge0$，则有精确恒等式
$$
          \nu_h^z|\bar s_B|^2
               =v_B^2+|\bar z_B|^2
                    +\operatorname{Var}_{\nu_h^z}(\bar X_B)
                    +\nu_h^z|\bar Y_B|^2 .                          \tag{8}
$$
后两项逐表至多 $2/(h\ell^3)$，由前面的行和界。按 (4)，[小相对熵中的块平方 (2)](inherit.md#小相对熵保留中尺度块平方的首项与系数)适用于 $\pi_h$。用其中第二式、条件 Jensen、(8) 及刚得到的四阶界，
$$
        \mathbb E_\Lambda(v_B-m)^2
           \le m^{-2}\mathbb E_\Lambda(v_B^2-m^2)^2
           \le C\big(r^{1+b}+(h\ell^3)^{-2}\big)\le C' r^{1+b}.
$$
于是对 (8) 取平均，左侧用块平方的第一式，右侧使用 (5)–(7)，得
$$
 \begin{aligned}
        2m(m_h^\circ-m)
           &=\mathbb E_\Lambda(v_B^2-m^2)
                              -\mathbb E_\Lambda(v_B-m)^2\\
           &\ge \frac{A}{4\pi}
                   \left[\sqrt{\lambda h}+n\sqrt{\lambda h+\mu^2}\right]
                                  -C r^{1+b}.
 \end{aligned}
$$
这里 $\mathbb E_\Lambda v_B=m_h^\circ$。所有带误差的均值比较在体积下极限或上极限中取相应方向即可，无须预设条件读数沿大周期的极限。结合 (2) 及 $A/m=\lambda$ 得 (1)。
