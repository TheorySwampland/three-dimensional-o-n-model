# 不同次数的分离高荷按一荷与二荷同时估计

**研究推导，待复核。** 三维最近邻铁磁单位球面，固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变态。先送热力学极限。写 $G(i,j)=\langle z_i\bar z_j\rangle$，$z=s^1+\mathrm i s^2$，
$$
        g_l=G(0,l e_1),\quad
        b_l^2=\langle z_0^2\bar z_{l e_1}^2\rangle,\quad
        B(d)=\max_{1\le l\le d}(l/d)^\rho b_l,\quad
        D(d)=\sqrt{g_{\lfloor d/16\rfloor}} .
$$
固定 $\rho>0$。以下用[同一纵轴的多种零方向](../replica/crossweak.md#偶数背景及两枚外腿)。在每个中心 $i$ 取
$$
                L_i=(e_1+\mathrm i v_i)\cdot s_i,
                    \qquad v_i\perp e_1,\quad |v_i|=1 .
$$
不同中心的 $v_i$ 任意，不要求在同一个复平面上读全部高荷。与[按三荷自身计费](../reconnect/three.md)相比，本页用二荷与一荷给价，不需要 W、牛顿平台或二荷向内纪录。

## 结论

固定 $n\ge1$，取 $n$ 个高荷中心 $i$，次数为固定整数 $m_i\ge2$，可逐点不同。另有 $l$ 枚普通标签 $U_j$ 及 $k$ 枚附加普通标签 $V_h$，$l,k$ 固定。普通标签均可取上述任意零方向或任一实单位方向。每个高荷中心与每枚 $U_j$ 分别指定自己的正整数距离下界 $d_i,d_j$，要求它到表中其余所有位置的最大范数距离至少达到该下界。
附加腿之间距离任意，特别允许两枚外端 $w,f$ 重合。则
$$
 \boxed{\qquad
    \left|\left\langle
        \prod_i L_i^{m_i}\prod_j U_j\prod_h V_h
                               \right\rangle\right|
      \le C_{\rho,(m_i),l,k,N}
           \prod_j D(d_j)\prod_i
                  \min\left\{\frac{B(d_i)^{m_i-1}}{D(d_i)^{m_i-2}},
                                    B(d_i)^{m_i/2}\right\}.
       \qquad}                                                     \tag{1}
$$
同样适用于任意指定的普通桥配对质量，条件是同一高荷中心的 $m_i$ 枚腿互不自配。实际普通桥的时间规范只会增加与总阶数有关的常数。三荷时每处可取三根不同实轴的 $X_iY_i Z_i$，每个中心的因子为 $\min\{B(d_i)^2/D(d_i), B(d_i)^{3/2}\}$。

若 $b_d\lesssim_\eta d^{p-3+\eta}$ 对每个 $\eta>0$ 成立，取 $\rho>3-p$ 和任意 $\epsilon>0$，则每枚三荷的第二种价格至多是 $C_\epsilon d^{3(p-3)/2+\epsilon}$。在全为三荷且同距离 $d$ 时，若另有 $n$ 枚彼此及与其余位置相隔至少 $d$ 的普通腿，各处的第一种价格和一根普通腿的价格相乘恰为 $B(d)^2$。

## 辅助点

只须证明所有普通腿也用相同形式的零方向，且点表中所有不同编号使用彼此不同的方向。事实上把有限多个方向选成在一个横向圆周上等距，除了同一处 $m_i$ 枚 $L_i$ 不可自配，任何其它配对的各次收缩 $1-v_i\cdot v_j$ 都有正下界。由实色配对权非负，这样可以逐一控制所需的全部配法，连同原表中系数有界的其它分量。

选 $A$ 充分大，只依赖固定的标签数与模型。对充分大的 $d_i$，取 $r_0\asymp_A d_i$ 为不超过 $d_i/256$ 的二次幂，使 $g_{r_0}\ge A D(d_i)^2$，见[逐点尺度比较](../../continuity/prediction.md#逐点的尺度比较)。固定 $\rho'>\max\{3,(\max_i m_i)\rho\}$，在不大于 $r_0$ 的正整数二次幂 $h$ 中选使 $h^{\rho'}g_h$ 最大的 $r_i$，置
$$
   i'=i+r_i e_1,\qquad a_i=\sqrt{g_{r_i}},\qquad
   b'_i=\max_{1\le h\le r_i}(h/r_i)^{\rho'} b_h .
$$
此处位置中的 $e_1$ 为第一格轴。有
$$
 \begin{gathered}
    g_h\lesssim(r_i/h)^{\rho'}g_{r_i}\quad(1\le h\le r_i),\qquad
    a_i^2\ge A D(d_i)^2,\qquad b'_i\lesssim a_i^2,\\
    D(d_i)(b'_i/a_i)^{m_i-1}
        \lesssim \min\{B(d_i)^{m_i-1}/D(d_i)^{m_i-2},\ B(d_i)^{m_i/2}\}.
                                                                    \tag{2}
 \end{gathered}
$$
事实上，对任意 $h$ 向下取最近二次幂即得 $g_h$ 的上界，再用[普通四腿比较](../../continuity/cut.md#两个交叉配对)的 $b_h\lesssim g_h$ 得到 $b'_i\lesssim a_i^2$。令 $t=r_0/r_i$，则 $a_i\ge\sqrt A\, t^{\rho'/2} D(d_i)$ 及 $b'_i\lesssim_A t^\rho B(d_i)$，这已给出第一种价格。又
$$
    D(d_i)(b'_i/a_i)^{m_i-1}
        \lesssim \frac{D(d_i)}{a_i}(b'_i)^{m_i/2}
        \lesssim t^{(m_i\rho-\rho')/2} B(d_i)^{m_i/2},
$$
即第二种价格。由[二荷下界](../twoplane/current.md#结论)有 $D(d_i)^2\gtrsim d_i^{-3}$，于是 $t^{\rho'}\lesssim d_i^3$。因 $\rho'>3$，$d_i$ 充分大时 $r_i\ge64$。

对下界不足固定常数的高荷中心，拆成 $m_i$ 个附加普通腿，保留它们不许相互自配的目标配法。已决定只估计各指定配对，因而可给它们另选 $m_i$ 种不同零方向来上控。剩余下界充分大的中心与这些附加腿仍有原来距离。若不剩高荷中心，直接用[普通磁腿的多标签交换](../../large-charge/labelexchange.md#多标签交换)逐根抽取普通配对即可。每个普通标签任两点的二点至多为各自 $D$ 的乘积乘常数，因为距离至少为两者所需下界的较大者。附加普通腿与自己都只需常数。

## 同时添腿和撤去辅助腿

在每个 $i'$ 放一枚新零方向 $L'_i$，也使其向量与已用向量及其余新向量有一致正的两两收缩。记
$$
                         M_0=\left\langle\prod_i L_i L'_i\right\rangle .
$$
则 $M_0\gtrsim\prod_i a_i^2$。确实只留原同平面 $z_i,\bar z_{i'}$ 中的全部接法，各收缩只差固定倍数。[多枚辅助偶极](../../large-charge/tensorhardy.md#多个辅助偶极的分母)的下界适用，因为不同辅助对之间各普通配对至多 $C A^{-1} a_i a_j$，同一对的普通磁二点为 $a_i^2$。这里不需要不同位置使用相同的 $r_i$。

取多项式

$$
 P(x,y,u,t)=\left\langle
       \prod_i L_i (L'_i+x_i)(1+y_i L_i)^{m_i-1}
          \prod_j(1+u_j U_j)\prod_h(1+t_h V_h)
                             \right\rangle .
$$
它是右半平面稳定的偶多项式，系数非负，常数项 $M_0>0$。确实先在[同纵轴稳定逼近](../insert/phase.md#同一纵轴和多种横向零向量)给每根腿独立参数，固定腿用源微分代零，其余每根作[只取常数和一次项](../replica/crossweak.md#偶数背景及两枚外腿)。具体而言对源 $s$ 用 $1+u\partial_s$ 再令 $s=0$，因稳定多项式的对数导数在右半平面实部非负，此步保持稳定或恒零。对辅助腿把 $1+u L'_i$ 改成 $x_i+L'_i$，即代 $u=1/x_i$ 再乘 $x_i$，仍保持右半平面稳定。最后合并同一 $y_i$ 的各个参数。零点性质由局部一致收敛及非零常数项得到。系数由配对展开非负，奇次项用全局反号。

给变量指定价格
$$
              x_i:\ D(d_i)/a_i^2,\qquad
              y_i:\ b'_i/a_i,\qquad
              u_j:\ D(d_j),\qquad
              t_h:\ 1 .
$$
下证 $P$ 每个二次项的系数至多为 $C M_0$ 乘相应两变量的价格之积，且 $M_0\lesssim\prod_i a_i^2$。因而把各变量分别代成同一个 $s$ 除以自己的价格，并除以 $M_0$，所得偶多项式无右半平面零点，故全为虚轴根，写成 $\prod_\nu(1+\lambda_\nu s^2)$，$\lambda_\nu\ge0$。二次界即 $\sum_\nu\lambda_\nu\lesssim1$，从而所有系数有界。由非负性，单取原表中 $\prod_i x_i y_i^{m_i-1}\prod_j u_j\prod_h t_h$ 的系数，它至多为
$$
           C M_0\prod_i\frac{D(d_i)}{a_i^2}
                          (b'_i/a_i)^{m_i-1}
                          \prod_j D(d_j)
                 \lesssim\prod_i D(d_i)(b'_i/a_i)^{m_i-1}
                          \prod_j D(d_j) .
$$
结合 (2) 即得 (1)。

## 二次项的计算

对位置 $i,i'$ 的普通腿赋权 $\omega=a_i$，对 $U_j,V_h$ 分别赋权 $D(d_j),1$。任意两枚不同普通腿的普通配对至多为其权的乘积乘常数，这里同一对 $i,i'$ 的普通配对是 $a_i^2$。

先看常数项和除 $y_i^2$ 以外的二次项。至多有两个位置由普通腿变为双荷，且两根方向相同，不能自配。对每个非零配法，先给双荷各指定一个符号，有两个时取相反符号。其余普通腿都能选择符号使每一对一正一负。故仅须上控同一平面内这些符号表的关联，任一原配法的贡献至多为相应新表的固定倍。

用[分离多点 (1)](../twoplane/envelope.md#分离多点)，平滑指数取 $\rho'$。对同时出现的 $i,i'$ 指定距离 $r_i$，对 $i'$ 已撤去的 $i$ 指定 $\lfloor d_i/2\rfloor$，对 $U_j$ 指定 $\max\{1,\lfloor d_j/2\rfloor\}$，对 $V_h$ 指定一。因 $i'$ 偏移小于 $d_i/64$，所需距离均成立。$V_h$ 之间重合时只用该文距离下截为一的约定。

* 每对 $i,i'$ 在 $i$ 为普通腿时至多付 $C a_i^2$，在 $i$ 为双荷时至多付 $C a_i b'_i$，因 $g_{r_i/4}\lesssim g_{r_i}$。这给出 $M_0$ 的上界和单添一枚 $y_i$ 的价格。
* 撤去 $i'$ 后，若 $i$ 为普通腿，则至多付 $C D(d_i)$，相比原来 $a_i^2$ 的因子恰为所取的 $x_i$ 价格乘常数。$U_j,V_h$ 的价格同理由其距离得到。
* 同时出现 $x_i y_i$ 时，$i'$ 已撤去且 $i$ 为双荷。这时用[无辅助腿的双荷 (3)](../twoplane/envelope.md#分离多点)，其距离为 $\lfloor d_i/2\rfloor$，$r=r_i\le d_i/256$，$g_{r_i/16}\lesssim g_{r_i}$，$g_{r_i}\ge A D(d_i)^2$。注意该文在此距离使用的普通价格是 $\sqrt{g_{\lfloor d_i/8\rfloor}}\le D(d_i)$。因此该双荷至多付

$$
        C b_{r_i/64}D(d_i)/a_i
             \lesssim a_i^2\frac{D(d_i)}{a_i^2}\frac{b'_i}{a_i} .
$$
正是所需的两个价格合用。

只剩 $y_i^2$，有一个三荷和其它普通腿。逐配法如前取同平面符号，使三荷全正。若还有普通正腿，由[与空背景多标签交换](../../large-charge/labelexchange.md#多标签交换)指定它抽出，伙伴只能是普通负腿。对每一对给付两腿权的乘积，重复直到只剩三荷与三枚普通负腿 $u,v,w$。若原本不足三枚负腿，系数为零。取
$$
   h=\frac{\delta_{i'}}{a_i}
             +\sum_{\xi\in\{u,v,w\}}\frac{\delta_{\xi}}{\omega_{\xi}},
       \qquad
   C_m=\left\langle z_i^m\overline{z(h)}^m\right\rangle .
$$
$C_1\ge a_i$。由[一个双荷与两个普通端 (8)](../../large-charge/tensorhardy.md#一个双荷与两个普通端)，$C_2\lesssim b_{\lfloor r_i/64\rfloor}\lesssim b'_i$。该式只需 $g_{\lfloor r_i/16\rfloor}\lesssim g_{r_i}$，伙伴距 $i$ 至少 $r_i$，且各自 $\sqrt{g_{|\xi-i|_\infty}}\lesssim\omega_\xi$，允许伙伴重复。由[同号次数的 Newton 不等式 (4)](../slow/quartic.md#在剩余背景上移动次数)，将两源取为 $\delta_i,h$，有
$$
 \frac{\langle z_i^3\bar z_u\bar z_v\bar z_w\rangle}
                  {\omega_u\omega_v\omega_w}
              \le C_3\lesssim C_2^2/C_1 \lesssim (b'_i)^2/a_i .
$$
这相当于把原来的 $a_i$ 乘以 $(b'_i/a_i)^2$，故所有二次项均符合指定价格。
