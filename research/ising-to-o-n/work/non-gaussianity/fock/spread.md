# 条件圆周中触外壁的全部根闭迹

**研究推导，待复核。** 取[两团对侧纯二荷](opposite.md#两座小盒)的三维零场最近邻三、四分量单位球面、偶周期磁化率端点及该温度的周期热力学极限 $\pi$。被测的条件圆周仍按[分离壳](hadamard.md#设定)读。设 $s$ 满足该两团估计的内外增长条件。外尺度 $R\ge C s$ 不要求纪录，$C$ 充分大。记
$$
       H=R/s,\qquad m_s=s^3 b_s,\qquad
       B_d=\max_{t\le d}(t/d)^\rho b_t,\qquad
       \widetilde B_R=\max_{t\le R}(t/R)^3 b_t .
$$
内端用原来的 $3/2<\rho<3$，外端取三。固定 $D=Q_s$，可以换成固定倍数盒、相应增大 $C$。

## 结论

$a$ 为一个平面的实际平方振幅，$\mu_{xx}^{a}$ 为给定该表后圆周的普通桥，质量 $a_x$。有
$$
 \boxed{\quad
  \left\|\frac1{m_s}\sum_{x\in D}
              \mu_{xx}^{a}\{\text{走出 }Q_R\}\right\|_{L^p(\pi)}
       \lesssim_p (1+R^2\widetilde B_R) H^{-c_\rho/\sqrt p},
                    \qquad 1\le p<\infty .
       \quad}                                                       \tag{1}
$$
不要求 $\sum_{x\in D}\pi z_x^2\bar z_0^2\lesssim s^3 b_s^2$。下文分格正是为避免估计同一小盒内无间隙的两个相反号标记。

## 分摊根的位置

固定 $m\ge2$ 为二次幂，$l=2m$，$k=lm$。先取首次从正第一坐标面出去的根闭迹，用[同方向的 $k$ 个平板](hadamard.md#六个方向中取一个) $D_j$。要求全部这些平板都至少有 $c_kR$ 实际时间，以 $\lambda(x)$ 表给定振幅后从根 $x$ 计入这部分的质量。去掉的部分在 (1) 中的每个固定阶矩至多是 $C_{p,k}e^{-c_{p,k} R}$，因为[短时间估计 (2)](hadamard.md#六个方向中取一个)对每根原始点腿都适用，费用至多一，而 $b_s^{-1}\lesssim s^\rho$。这里仅用该估计中按步列取首次访问点的部分。

设 $\lambda(D)>u m_s$。把 $D$ 用有限个边长 $s$ 的半开格胞覆盖，某个母胞承载至少固定比例的这份质量。取
$$
                        \eta=(3-\rho)/2>0.
$$
有一座边长 $d\le s$ 的格胞 $B$ 及其中 $k$ 个子胞 $E_1,\ldots,E_k$，使
$$
       \lambda(E_j)\gtrsim_k u(s/d)^\eta d^3 B_d\quad(1\le j\le k). \tag{2}
$$
这些子胞两两相距至少 $c_k d$，仅在 $d$ 有界时允许重合。给定 $d$，候选方案至多 $C_k(s/d)^3$ 种。

具体地，每次把母胞各向等分为 $J$ 份，$J$ 为固定大二次幂。若有 $k$ 个下层子胞互距至少 $d/J$ 且各有母胞的 $1/(2J^3)$ 份质量，就停止。否则用极大分离子集及其邻近子胞覆盖全部达到此份额的子胞。这些胞共带至少一半质量，数目至多 $C k$，故有一个子胞承载固定比例 $c(k)$，与 $J$ 无关。对该子胞继续，因
$$
          (d/J)^3 B_{d/J}\le J^{-(3-\rho)}d^3 B_d
$$
可取 $J$ 使 $c(k) J^{3-\rho}\ge J^\eta$。当 $d<J$ 时取全部 $E_j=B$。顶层用 $B_s\lesssim b_s$，常数含固定的 $J$。这就给出 (2)。

## 同号行与混合行

对一个候选方案，把每个 $E_j$ 配一片不同的 $D_j$，置
$$
            P_j=\frac{\displaystyle\sum_{y\in D_j,x\in E_j}
                                z_y^2\bar z_x^{\,2}}
                            {R^3\widetilde B_R\,d^3 B_d}.
$$
若初始覆盖超出 $D$，将各胞与 $D$ 取交。记 $U_j=\langle P_j\rangle_a$，各组 $m$ 片的 $U_\sigma$ 按[正交符号表 (3)](hadamard.md#两个方向的乘积)定义。闭迹在平板的时间标记切开后，
$$
              U_j\gtrsim_k
           \frac{\lambda(E_j)}{R^2\widetilde B_R\,d^3 B_d}.          \tag{3}
$$
对于一组的全正行和从不同组各选的一行，有
$$
           \pi U_+\lesssim_m H^{-m},\qquad
                          \pi\prod_b U_{\sigma_b}\lesssim_m1 .       \tag{4}
$$
像[分离平板 (4)–(5)](hadamard.md#两个方向的乘积)那样，先用 Ginibre 合并不同组，再在 $R/4$ 附近反射。外侧反射平方按每片 $\widetilde B_R^2$ 付费。对于内侧的反射平方，混合行用[逐腿界](../twoplane/envelope.md#分离多点)，全部内点及其镜像至少相隔 $c_k d$，每点付 $C_k B_d$。全正行的内侧反射平方恰有两团相反号、每团内部同号，用[对侧纯二荷 (1)](opposite.md#两座小盒)，开根后另得 $C_m H^{-m}$。在 $d<J$ 时，$B_d$ 有固定正底，混合行用模长一，全正行的反射平方用普通腿全部跨面给出 $C_m g_{\lfloor R/8\rfloor}^{2m}$，同样成立。至此可对所有标记位置求和。

## 汇总门槛

令 $v\ge1$，取
$$
      u=C_m R^2\widetilde B_R H^{-1/(8m)} v,\qquad
                           F=v(s/d)^\eta .
$$
用充分大的固定 $C_m$。由 (2)、(3)，全部 $U_j\ge H^{-1/(8m)}F$。若某一组的非首行均小于 $H^{1/4} F^{m/2}$，则该组全正行由正交符号表下界为 $H^{-3m/8}F^{m^2/2}$。否则每一组都能选一枚不低于该门槛的混合行。两种情形分别用 (4) 的第一、二式，得到这一方案的概率至多
$$
                          C_m H^{-m/2}F^{-m^2/2}.
$$
取 $m$ 使 $\eta m^2/2>4$。计入候选数再对 $d$ 求和，
$$
                 \Pr\{\lambda(D)>u m_s\}
                          \lesssim_m H^{-m/2}v^{-m^2/2}.
$$
还取 $m^2/2\ge 2p$，保持 $m\lesssim_\rho\sqrt p$。对 $v$ 积分，再加回小时间项并合并六个方向，得到 (1)。
