# 交换子代数中的外势和短柱解析延拓

**条件定理，研究推导待复核。** 接[带荷短柱](panel.md)。记 $Q$ 为总整数荷，$\beta_\theta=\operatorname{Ad}e^{\mathrm i\theta Q}$，$\alpha_t=\operatorname{Ad}e^{\mathrm i tD_\epsilon}$。设冯诺依曼代数 $\mathcal A$ 包含
$$
         \alpha_t(F(M)),\qquad |t|<b ,
$$
其中 $F$ 遍历有界 Borel 函数，$M$ 为同一正方面磁迹，$b$ 为任意固定正数。这一包含不要求 $\mathcal A$ 为单一双锥。给定任意小的 $\delta>0$，对任意充分小的固定 $\epsilon>0$，有
$$
 \boxed{\quad
  \sup_{\substack{Y=Y^*\in\mathcal A'\\D_\epsilon-mQ-Y\ge0}}
                (\Omega,Y\Omega)\le -(c_*-\delta)m^3
                          \qquad (m\text{ 充分大}) .
 \quad}                                                            \tag{1}
$$
$Y$ 自伴有界，范数可任意大。关键是把外势的影响限制在一枚正生成元的谱上。无须带荷收缩在真空有接近一的成功率。

## 取一枚低能投影

可设 $0<\delta<c_*/2$。若 (1) 失败，下述量可沿无穷大的一列取到
$$
    K=D_\epsilon-mQ-Y\ge0,\qquad
    (\Omega,K\Omega)<(c_*-\delta)m^3,\qquad
    E'=(c_*-\delta/2)m^3 .
$$
取 $\chi=\mathbf1_{[0,E']}(K)\Omega$。则 $\|\chi\|\le1$ 且 $(\chi,\Omega)\ge c_\delta>0$。对有界 $C=F(M)$ 和 $|t|<b$，有
$$
      \alpha_t(C)= e^{\mathrm i tK}\beta_{mt}(C)e^{-\mathrm i tK}.
                                                                    \tag{2}
$$
事实上 $D_\epsilon-mQ$ 的演化在该区间把 $C$ 保留在 $\mathcal A$。有界扰动的相互作用绘景只涉及同这枚 $C$ 交换的移位 $Y$，展开 Dyson 级数即得。无须 $Y$ 与 $Q$ 交换。

用[短柱 (1)](panel.md#磁表和结论)，取 $\eta=\delta/8$，先定层数 $l$，再选大 $T_0$，最后定小 $\epsilon$。取该页的 $q$，于是
$$
         p_q\ge \exp((c_*-\delta/8)Lm^2-Lq)/(C_l m^2)
                   \ge \exp(-C'_l Lm^2).
                                                                    \tag{3}
$$
令 $A=T_0^\kappa$，其中 $\Delta/2<\kappa<1$。把各层 $C(v)$ 改为 $C_A(v)=C(v)\mathbf1_{|M|\le A m^2}$。这是对复 $v$ 算子范数整解析的有界乘子，实角旋转使 $v$ 加 $\mathrm i\theta$。相应向量记为 $R_q^A$。在尚未加 $L$ 偏移时，层偏移模至多一，故由[面迹界 (3)](panel.md#留下一个荷及其远处范数)、Hölder 和反射范数不超过普通二阶范数，有
$$
             \|R_q^A-R_q\|
                  \le e^{C_l m^2-c_l A^{2/\Delta}m^2}
                  \le e^{-Lm^2}p_q .                               \tag{4}
$$
最后只须把 $T_0$ 取大，$C'_l$ 的统一性保证了这一点。由 (3) 和[远处范数 (2)](panel.md#磁表和结论)，对每个固定小 $a>0$
$$
            \|e^{-aD_\epsilon}R_q^A\|/p_q
                    \le C_{a,\epsilon,L,l} m^2 .                   \tag{5}
$$

## 沿实轴逐层更换生成元

对 $\Im z\ge0$ 写
$$
               f(z)=p_q^{-1}(\chi,e^{\mathrm i zD_\epsilon} R_q^A).
$$
此函数全纯于开上半平面，连续到实轴。以下说明它在 $|\Re z|<b$ 时还能延拓到 $\Im z\ge-L/m$。令 $z_j=z+\mathrm i x_j$，用[原来的层顺序](panel.md#磁表和结论)。对前后两组共同角暂时不积分，分别为 $\theta,\theta'$，写 $B_j=C_A(v_j+\mathrm i\theta_j)$。当
$$
        \Im z_1<\cdots<\Im z_k\le0\le
                 \Im z_{k+1}<\cdots<\Im z_{2l}
$$
时，左 $k$ 层用 $K$，右边用 $D_\epsilon$。具体地在 $\chi$ 和 $\Omega$ 间插
$$
 \begin{aligned}
 &e^{\mathrm i z_1K}\widetilde B_1
       e^{\mathrm i (z_2-z_1)K}\cdots
             \widetilde B_k e^{-\mathrm i z_k K} \\
 &\hspace{24mm}\cdot e^{\mathrm i z_{k+1}D_\epsilon} B_{k+1}
      e^{\mathrm i(z_{k+2}-z_{k+1})D_\epsilon}
                        \cdots B_{2l},\\
 &\hspace{14mm} \widetilde B_j=C_A(v_j+\mathrm i\theta_j+\mathrm i m z_j).
 \end{aligned}                                                     \tag{6}
$$
首段空时按恒等，余下式子按有序乘积理解。左端的增长只作用在 $K\le E'$ 的向量上，范数至多 $\exp((-\Im z)E')$。其余所有传播均为收缩。每次 $\Im z_j=0$ 时，两种表示由 (2) 完全相同。确实相邻的同种传播可以合并，边界上只需对第 $j$ 枚有界乘子使用实时间等式。逐条带连续拼合给全纯延拓，保留共同角的 Fourier 投影和 $p_q$ 分母。这里没有把未必有复时间延拓的 $Y$ 跨过磁表。

在底边 $\Im z=-L/m$，恰有前 $l$ 层改用 $K$，每个 $\widetilde B_j$ 的实偏移恰为
$$
                v_j+L-r_j=L .
$$
共同角上取荷 $-q$，由周期整解析性可撤去这份共同实偏移，恰提出 $e^{-Lq}$。于是底边
$$
       |f(z)|\le p_q^{-1}
            \exp\big[E'L/m-Lq+C_l A m^2\big]
                   \le e^{-c_\delta Lm^2} .                         \tag{7}
$$
后 $l$ 层的偏移模仍至多一。此处固定 $l$ 后再选 $T_0$，用到 $A=o(T_0)$。在整条带上只需粗上界 $|f(z)|\le e^{C_{L,l}m^2}$，因为 (6) 内偏移实部模至多 $L+1$。上半平面亦有这个粗界，均与 $Y$ 的范数无关。

## 只需多项式比例

取矩形 $|\Re z|<b/2$，$-L/m<\Im z<b/2$。先取固定 $a>0$ 足够小，后令 $m$ 足够大。底边在 $\Im z=a,\ |\Re z|\le b/4$ 上的调和测度一致任意接近一。由 (7) 和粗界的两常数定理，得某个固定 $c>0$ 使
$$
                    |f(u+\mathrm i a)|\le e^{-c m^2}
                                      \quad (|u|\le b/4).
$$
现在才用 (5)。在 $\Im z\ge a$ 整个上半平面只有 $C m^2$ 的上盖。上述线段在 $z=\mathrm i(a+B\log m)$ 处的调和测度至少 $c_B/\log m$，故对任意固定 $B>0$
$$
                     |f(\mathrm i(a+B\log m))|\longrightarrow0 .
$$
而 $D_\epsilon$ 有单一真空及[真空外谱隙](../../../ising-to-o-n/work/xy-cft/screen/trace.md#每对二值报告给出定量互信息) $\gamma_\epsilon>0$。由 (4)–(5)，同一值为
$$
       (\chi,\Omega)(1+O(e^{-Lm^2}))+O(Cm^{2-B\gamma_\epsilon}).
$$
选 $B>3/\gamma_\epsilon$ 与低能投影下界矛盾，得 (1)。两次延拓的次序允许 $\epsilon$ 和准备表的所有尺度都预先固定，也允许 $\mathcal A$ 仅在一条很薄的实时间带内包含这些乘子。
