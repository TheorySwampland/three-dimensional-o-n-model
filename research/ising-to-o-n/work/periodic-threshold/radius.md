# 固定后验温度和记录长度仍保留全部磁化率

## 球面上的模型

在三维偶周期立方格上取 $3\le N<\infty$，体积 $V=L^3$，沿三个正方向取每条格边一次，写 $G=\nabla s$，实边坐标数是 $dV$，$d=3N$。$Z_{L,b}(H)$ 是最近邻逆温度 $b$、实向量场 $H$ 的配分函数，$h$ 表示沿第一轴的均匀场。普通模型的每点压强、增压和正场磁化记为 $p_\alpha(h),P_\alpha(h),M_\alpha(h)$，$h$ 直接乘自旋进入指数。置
$$
 c_{\alpha,h}=\lim_L V^{-1}\langle |G|^2\rangle_{\alpha,h}
          =6-2\partial_\alpha p_\alpha(h).
$$
此处和下文的 $L$ 沿偶数。$|G|^2=6V-2\sum_{ij}s_i\cdot s_j$。由[零场分类](../continuity/sphere.md)和[正场唯一性](../continuity/face.md)，同一参数下所有平移不变态键能相同，故该导数存在，$c_{\alpha,h}$ 随 $(\alpha,h)$ 连续，包括 $h=0$。这也可由平移不变态的局部紧性和压强割线得到。压强凸性给出 $c_{\alpha,h}$ 随 $\alpha$ 不增。

固定任意 $0<\alpha<b$，令
$$
         t=b-\alpha,\qquad q=d t+t^2 c_{\alpha,0}.
$$
以 $\sigma_q$ 记实边空间中 $|y|^2=qV$ 的球面均匀概率。定义
$$
 A_{L,b,q}(h)=V^{-1}\log\int Z_{L,b}(\nabla^*y+h)\,d\sigma_q(y),
 \qquad
 d\omega_{L,b,q,h}(y)=
 e^{-V A_{L,b,q}(h)}Z_{L,b}(\nabla^*y+h)\,d\sigma_q(y).
$$
这里半径与后验逆温度都固定，只有外加的齐次场 $h$ 改变。以下先取体极限。

**定理。** 在零的一个邻域，$A_{b,q}(h)=\lim_L A_{L,b,q}(h)$ 存在。写 $B(h)=A_{b,q}(h)-A_{b,q}(0)$，则
$$
 \boxed{\qquad
    \lim_{h\downarrow0}\frac{B(h)}h=m_*(\alpha),\qquad
    \lim_{h\downarrow0}\frac{2B(h)}{h^2}=\frac{\chi(\alpha)}N .
 \qquad}                                                           \tag{1}
$$
$\chi$ 是原始周期极限的零场点积磁化率，允许 $+\infty$。定量地，当 $\alpha$ 在正紧区间、$0<t\le T<\infty$，对一致充分小的 $h>0$ 有
$$
 \boxed{\qquad
 c\min\{P_\alpha(h),h^{8/5}t^{-2/5}\}\le B(h)\le P_\alpha(h).
 \qquad}                                                           \tag{2}
$$
在 $N=3,4$ 时左端还可换成 $c\min\{P_\alpha(h),h^{4/3}t^{-2/3}\}$。常数允许依赖 $N,T$ 和所取紧区间。

写 $\omega_h=\omega_{L,b,q,h}$，记 $D$ 为相对熵。仅对记录方向作检验就有
$$
  B(h)-C(1+t^{-3})h^2
 \le\liminf_L V^{-1}D(\omega_0\Vert\omega_h)
 \le\limsup_L V^{-1}D(\omega_0\Vert\omega_h)\le B(h).                \tag{3}
$$
因而当 $\chi(\alpha)=\infty$，在 $h^{2/13}=o(t)$、$t\le T$ 时，这个相对熵密度与 $B(h)$ 之比在上下极限中都趋于一。这里 $\alpha$ 固定，允许 $t=t(h)\to0$。反过来，$\chi(\alpha)<\infty$ 时熵密度至多 $C_\alpha h^2$。

## 一　先按长度积分

对 $0<u<b$ 取高斯记录 $Y=uG+\sqrt u\,\xi$，先验为逆温度 $b-u$、均匀场 $h$ 的普通周期律，$\xi$ 是独立标准高斯。记 $Y$ 的律为 $\rho_{u,h}$。对 $\gamma_u=\mathcal N(0,u I)$，直接配方给
$$
 d\rho_{u,h}(y)=
 \frac{Z_{L,b}(\nabla^*y+h)}
      {e^{3uV}Z_{L,b-u}(h)}\,d\gamma_u(y).                          \tag{4}
$$
所以给定 $|Y|^2/V=q'$，方向律恰是 $\omega_{L,b,q',h}$，不含 $u$。

在 (4) 下，
$$
         |Y|^2/V\ \longrightarrow\
          q_u(h)=du+u^2c_{b-u,h}\qquad\text{依概率}.                \tag{5}
$$
确实 $|G|^2/V$ 集中于 $c_{b-u,h}$，因为它的对数矩母函数除以 $V$ 有在零点可微的极限，用任意充分小的正负参数作指数界即可。高斯平方和与交叉项用二阶矩。给定 $h$，$q_u(h)$ 严格递增，且对 $u'>u$，$q_{u'}(h)-q_u(h)\ge d(u'-u)$。故对充分小的 $|h|$，存在唯一 $t_h\in(0,b)$ 满足 $q_{t_h}(h)=q$，并有
$$
             |t_h-t|\le d^{-1}t^2|c_{\alpha,h}-c_{\alpha,0}| .      \tag{6}
$$
若在 $N,T$ 和 $\alpha$ 的正紧区间内选参数，右端一致为 $o(t^2)$。可在 $[t/2,2t]$ 内且与 $b$ 隔开固定正距离的区间上用介值定理，因 $b-t$ 有统一正下界。

令
$$
 \Psi(u,h)=p_{b-u}(h)+3u+
      \tfrac12\left(\frac q u-d-d\log\frac{q}{du}\right).
$$
则
$$
         A_{b,q}(h)=\Psi(t_h,h)=\inf_{0<u<b}\Psi(u,h).              \tag{7}
$$
为证明第一步，将 (4) 限制在 $||Y|^2/V-q|\le\epsilon$，取 $u=t_h$。由 (5) 左侧概率趋于一。右侧按半径积分，
$$
 |A_{L,b,q'}(h)-A_{L,b,q}(h)|
           \le\sqrt{12}\,|\sqrt{q'}-\sqrt q|,
$$
因为径向缩放的指数差由 $|G|\le\sqrt{12V}$ 控制。$\gamma_u$ 下 $|Y|^2/V$ 的密度正比于 $(q')^{dV/2-1}\exp[-Vq'/(2u)]$，归一常数为 $(V/(2u))^{dV/2}/\Gamma(dV/2)$。由 Stirling，先取 $L$ 极限再令 $\epsilon\downarrow0$，该壳概率的对数除以 $V$ 趋于 $-(q/u-d-d\log(q/(du)))/2$。于是上、下极限都给出 (7) 第一式。第二式由
$$
                   \partial_u\Psi(u,h)=(q_u(h)-q)/(2u^2)
$$
及其符号立得。$h>0$ 时 $t_h$ 连续，按 (7) 在两个端点极小参数夹住差商，有
$$
               B'(h)=M_{b-t_h}(h).                                \tag{8}
$$
有限图 $A_{L,b,q}$ 凸，故其导数也在这里收敛到 (8)。

## 二　长度约束的代价

写 $\delta=|t_h-t|$。由 (7) 的导数及 $q_u(0)$ 的增长下界，
$$
  P_{b-t_h}(h)+\frac{d\delta^2}{16t^2}
        \le B(h)\le P_\alpha(h),\qquad
  0\le P_\alpha(h)-B(h)\le C t^2|c_{\alpha,h}-c_{\alpha,0}|^2.       \tag{9}
$$
第二式在 $h$ 固定时把 $\partial_u\Psi$ 从 $t_h$ 积至 $t$，全段分子绝对值至多 $t^2|c_{\alpha,h}-c_{\alpha,0}|$，再用 (6)。第一式中的下界是对 $h=0$ 的 $\Psi$ 积分，故含有与第二式不同的逆温参数。

由 $b-t_h\to\alpha$ 和[磁化连续性](../continuity/sphere.md)，
$$
        m_*(b-t_h)\le B(h)/h\le P_\alpha(h)/h
$$
给 (1) 第一式。又由[跨温度平方倒数](inverse.md)及 $hM/2\le P\le hM$，
$$
             P_{b-t_h}(h)\ge
         \frac{c h^2}{\sqrt{\delta+h^2/M_\alpha(h)^2}} .
$$
若 $\delta\ge (h^2t^2)^{2/5}$，用 (9) 第一行的平方项。否则将此上限代入分母，得到 (2)。当 $N=3,4$ 时，用[一次倒数](../phase-diagram/reciprocal.md)，分母换成 $\delta+h/M_\alpha(h)$，分界取 $(h^2t^2)^{1/3}$，即得所述改进。

当 $\chi(\alpha)=\infty$，由[小场下界](field.md)知 $P_\alpha(h)/h^{3/2}\to\infty$，(2) 即给 (1) 第二式。当 $\chi(\alpha)<\infty$，其附近的周期磁化率一致有界，见[局部切面收缩](../phase-diagram/susceptibility.md)。对 $0<v\le h$，横向行和 $S_L(v)=M_L(v)/v\le\chi_L/N$，故[平方倒数证明中的式 (1)](inverse.md)给 $|\partial_\alpha S_L(v)|\le C$。对 $v\,dv$ 从零积分，传体极限，得到 $|c_{\alpha,h}-c_{\alpha,0}|\le C h^2$。固定 $\alpha$ 时 $M_\alpha(v)/v\to\chi(\alpha)/N$，上界由有限图，下界保留横向行和中任意有限多项再撤场，见[零场读数](star.md)。于是 (9) 的第二式给 $2B(h)/h^2\to\chi(\alpha)/N$。

## 三　从高斯长度转到确定长度

记 $Z_v(y)=Z_{L,b}(\nabla^*y+v)$。取 $a=0$ 或 $a=h$，分别令 $u=t$ 或 $u=t_h$。由[后验指数矩](exponential.md)及在 (4) 下给定 $y$ 的真实自旋律，
$$
 \mathbb E_{\rho_{u,a}}\frac{Z_{a+h}(Y)Z_{a-h}(Y)}{Z_a(Y)^2}
                     \le \exp\{C(1+u^{-3})h^2 V\}.
$$
这条界在给定确定长度后的形式是
$$
 \limsup_L V^{-1}\log
        \mathbb E_{\omega_a}\frac{Z_{a+h}(Y)Z_{a-h}(Y)}{Z_a(Y)^2}
                         \le C(1+t^{-3})h^2 .                      \tag{10}
$$
确实保留 (5) 所给的 $\epsilon$ 壳，在每个长度上对条件均值作比较。上式被积函数的对数径向变化至多 $4\sqrt{12} V|\sqrt{q'}-\sqrt q|$，条件方向密度比的对数绝对值还至多 $2\sqrt{12} V|\sqrt{q'}-\sqrt q|$。故除以壳概率后的指数界，先取体积上极限再送 $\epsilon\downarrow0$，即为 (10)。这里不要求高斯记录在精确给定长度处有原子。

对 $a=0$，用反号对称和 Jensen，
$$
 0\le \mathbb E_{\omega_0}\log (Z_h/Z_0)
        =\tfrac12\mathbb E_{\omega_0}\log (Z_h Z_{-h}/Z_0^2).
$$
左端非负由对数凸性。(10) 给出 (3)。对 $a=h$，用
$$
 0\le h\,\partial_h\log Z_h-\log (Z_h/Z_0)
                            \le\log(Z_{2h} Z_0/Z_h^2)
$$
及 (8)，得到正向熵的另一个估计，
$$
 \begin{aligned}
 hB'(h)-B(h)-C(1+t^{-3})h^2
 &\le\liminf_L V^{-1} D(\omega_h\Vert\omega_0)\\
 &\le\limsup_L V^{-1} D(\omega_h\Vert\omega_0)
 \le hB'(h)-B(h).
 \end{aligned}                                                      \tag{11}
$$
最后，当 $t/h^{2/13}\to\infty$，$(1+t^{-3})h^2=o(h^{8/5}t^{-2/5})$ 且为 $o(h^{3/2})$。故 (2)、(3) 给出定理余下的比值结论。

## 阈值读法

给定任意 $b>0$，将 $q$ 从零增加到 $db+b^2c_{0,0}$，$q=dt+t^2 c_{b-t,0}$ 与 $0<t<b$ 严格单调对应，$c_{0,0}=6$。于是原模型全部 $0<\alpha<b$ 的两种磁化读数都可以在**同一**后验温度 $b$ 用不同半径、没有径向积分的模型测量。

若 $b<\beta_{\rm ord}$，这些球面上的一阶读数均为零。证明对每个这样的 $b$，每个上述内点半径都有 $\liminf_{h\downarrow0}\liminf_L D(\omega_0\Vert\omega_h)/(Vh^2)<\infty$，就推出 $\beta_*=\beta_{\rm ord}$。这由 (1)、(3) 给出等价检验，因为正磁化时零场旋转混合的点积二点在大距离趋于磁化长度的平方，故原有的阈值次序是 $\beta_*\le\beta_{\rm ord}$。这里尚未从零一阶读数推得这个熵界。
