# 在原格自由壁上取得略高于一阶的相对矩

**研究推导，待复核。** 三维临界零场自由 XY。用[带二阶余项的真实消元](../extended/height.md#在全部真实前向段上)，基点 $P$ 只要求每个非磁物理荷的底能均不等于三。原格长度 $R=e^t$，访问段 $I$ 在该点固定小邻域内，延用
$$
     M(t)=\min(t^\xi,\operatorname{dist}(t,\partial I)),\quad
     a(t)=H_\nu(t)+\sigma(t),\quad
     \sigma(t)=e^{-t^{\xi/2}}+e^{-\nu\operatorname{dist}(t,\partial I)}.
$$
令 $S_l$ 为最大模格盒 $Q_l$ 的真壁，$p$ 为全格自由态，$\pi_l$ 为 $Q_{4l}$ 内自由律。读数 $X$ 支在 $Q_l$ 时写
$$
             m_{l,u}(X)=\|E_p[X\mid S_l]\|_{L^u(\pi_l)} .
$$
向量按分量和。$u=1,2$ 即先前的 $m_l,p_l$。真壁可以整体平移。

## 结论

有 $u_*>1$ 及 $\beta_0>0$，随后 $\nu>0$ 可任意充分小。在足够晚的实段且 $M=M(t)$ 足够大时，对
$e^{-\beta_0 M}\le q\le e^{\beta_0 M}$ 有
$$
 \boxed{\begin{aligned}
       m_{qR,u_*}(\mathcal T_R)&\le C q^{-3},\\
       m_{qR,u_*}(\mathcal V_R)&\le C a(t) q^{-4}e^{\nu|\log q|}.
 \end{aligned}}                                                      \tag{1}
$$
使用[真格应力与散度](../copy/stress.md#网和原格模板)。因外面再给更远真角即先经这份内核，同样可用全格真律下的条件范数，只改常数。确实 $S_l$ 的真实边缘受 $C\pi_l$ 上盖，见[一次外删](../operator/wall.md#两个删边权)。任意包含相同四倍盒的自由参考也可作此更换。

要点是梯度消元留下的各个**差项**有二阶粗界，费用里仍带 $a(t)$。如果只在最后把整份细网散度的一阶界与原始二阶界插值，会丢掉速度的幂。

## 从细网到任一粗网

先在 $q=1$ 证明。固定长度单位 $R$，用相对网距 $h$ 及相应裁剪倍数 $(1+\log(1/h))^{A_0}$，记两种原始插入为 $\mathcal T(h),\mathcal V(h)$。对 $\zeta_R\le h\le h_0$，$h_0$ 固定充分小，按[不同网距的比较 (3)](../copy/stress.md#逐尺度的自由壁界)和[一格差分的矩](../copy/stress.md#格差与单镜的基本估计)，两相邻倍比网的差 $D_h$ 满足
$$
          m_{R,1}(D_h)\le C h^c,\qquad
          m_{R,2}(D_h)\le C h^{-C_0}.
$$
固定 $u_0>1$ 足够接近一，用同一条件预测插值，得 $m_{R,u_0}(D_h)\le C h^{c/2}$。相加到固定网距就证明应力的界。对散度仅相加到
$$
                  h_c=e^{-\eta M},\qquad Y=\mathcal V(h_c).
$$
只要 $\eta$ 先固定，$\nu<c\eta/4$，则 $\mathcal V_R-Y$ 的相应 $u_0$ 阶范数至多 $C a(t)^2$，因为 $a(t)\ge e^{-\nu M}$。

## 粗网散度的逐层差

取[实际梯度消元](../extended/filter.md#同一组模板的两种消元)的 $B,\delta,R^\nabla_l$。先令 $\eta$ 足够小，再取 $\alpha_0>0$ 充分小，$L=\lfloor\alpha_0 M\rfloor$，$l_j=R B^{-j}$。设
$$
       Y_0=Y,\qquad
       Y_k=R^\nabla_{l_1}R^\nabla_{l_2}\cdots R^\nabla_{l_k}Y
                               \quad(1\le k\le L).
$$
因此先从第 $k$ 层处理，保留原来的格读数，不将中间预测当作新的输入。对某些 $\omega,\omega'>0$ 有
$$
      m_{R,1}(Y_k)
          \le C e^{-\omega k} a(t)+C e^{-\omega' M}
                    \quad(0\le k\le L).                            \tag{2}
$$
这是[未切开梯度的估计 (3)](../extended/history.md#真实格点散度的闭性尾)的逐个起始层版本，以下补充选参。$m_{l_j,1}(Y)\le C B^{(4+\nu)j}a(t)$ 由[各壁上一阶界](../copy/speed.md#相对尺寸上的两份预测)和一次换网。所有 $j\le L$ 的网距比较代价及离散闭性误差至多 $C e^{-c_1\eta M+C_1 L}$，由[粗化起点](../extended/truncate.md#真实散度臂)。每次减去精确梯度不改变该闭性误差。各中间输入在本层的二阶粗界至多 $C e^{C_2\eta M+C_3 L}$。事实上原粗网有该界，所减各项为一枚按本层归一的光滑模板整体格差，系数由一阶预测乘固定的逐层常数上盖。各壁时刻到段右端的距离至少 $M$，故[一步高度余项](../extended/height.md#在全部真实前向段上)中这部分至多 $C e^{-\gamma M+C_2\eta M+C_3 L}$。相加这些小量，先取 $\eta$、再取 $\alpha_0$，可使合并项有 $\omega'>0$。其它项只须将起点上盖乘 $B^{-(4+6\delta)k}$，得 (2)。$\nu$ 可留到最后选，譬如 $\omega=4\delta\log B$。

令 $X_k=Y_{k-1}-Y_k$。它只由 $R^\nabla_{l_1}\cdots R^\nabla_{l_{k-1}}$ 作用于 $(1-R^\nabla_{l_k})Y$ 给出。后一读数的所有系数由 $C m_{l_k,1}(Y)$ 控制，再向外每一层用固定粗费用，故
$$
             m_{R,2}(X_k)\le C e^{C_4 k} a(t).
$$
这里直接对留下的各份光滑梯度取二阶矩，不出现 $\|Y\|_2$。配合 (2)，$\nu$ 充分小，对某个 $\omega_1>0$ 有
$$
             m_{R,1}(X_k)\le C e^{-\omega_1 k}a(t).
$$
两者插值得 $u_1\in(1,u_0]$，使各项 $m_{R,u_1}$ 之和至多 $C a(t)$。最后 $Y_L$ 的一阶界至多 $C a(t)e^{-\omega_2 M}$，二阶至多 $C e^{C_5 M}$，$\omega_2>0$。再用 $a(t)\ge e^{-\nu M}$ 并略降一次 $u_1$ 即给 $Y_L$ 的同一上界。因为
$Y=\sum_{k=1}^L X_k+Y_L$，这证明 $q=1$ 的第二式。

## 改变半径

若 $R'=qR$ 在所给范围，$M(t+\log q)\ge M(t)/2$，$a(t+\log q)\le e^{\nu|\log q|}a(t)$。在 $R'$ 单位中比较 $q^3\mathcal T_R,q^4\mathcal V_R$ 和其自身的两份细网。两张细网的相对尺度均为 $\zeta_{R'}^{1+o(1)}$，因为 $|\log q|\le\beta_0 t^\xi=o(\log(1/\zeta_R))$ 且 $t+\log q\sim t$。裁剪倍数也仍可用。按第一步的相邻网相加及略高阶插值，小量为 $\zeta_{R'}^{c'}$，能被 $a(t)$ 吸收。这就得到 (1)。

## 一枚磁腿旁的相消

令 $\Phi(x)$ 表最近格点的单色自旋除以实际 $N_R^{1/2}$，$X$ 取一枚 $\mathcal T_R$ 或 $\mathcal V_R$ 分量，次数 $k=3,4$。写
$$
    b_3(r)=1,\qquad b_4(r)=a(t)r^{-\nu}\quad(r<1).
$$
在 $x$ 处与 $z$ 相距 $r\ll d\le1$，$r\ge e^{-\beta_0 M/2}$。令 $\lambda$ 为[一荷主项](../extended/contact.md#一荷的自由壁余项)对 $r^k X(z)\Phi(x)$ 的系数，按同一个 $\Phi(x)$ 作参照。它只依赖读数种类、层和相对格位移。可选某个 $u>1$ 及 $\alpha_1>0$ 使
$$
 \boxed{\quad
    |\lambda|\le C b_k(r),\qquad
    m_{dR,u}\big(r^k X(z)\Phi(x)-\lambda\Phi(x)\big)
           \le C b_k(r) d^{-\Delta_0}(r/d)^{\alpha_1}.
       \quad}                                                       \tag{3}
$$
其中 $\Delta_0<3/4$ 是[实际磁单位上幂](../aperture/kernel.md#两阶接线)。壁在 $x$ 中心，$r,d$ 用物理单位。

事实上把两枚先各自在半径 $c rR$ 的互离小盒预测，磁腿以[全正边界上界](../aperture/principal.md)控制，$X$ 用 (1)。得在包含两只四倍盒的 $C rR$ 壁上，一阶界为 $C b_k(r)a_{\lfloor rR\rfloor}/a_{\lfloor R\rfloor}$，$u_*$ 阶界至多 $C b_k(r)r^{-\Delta_0}$。代入[一荷壁估计 (1)](../extended/contact.md#一荷的自由壁余项)，在 $dR$ 壁得到 (3) 的一阶版。$u_*$ 阶传到 $dR$ 壁仍有上述粗界，由塔式、条件收缩及四倍盒比较。选 $u$ 足够接近一插值即得正幂 $\alpha_1$。整个选择可先留 $\nu$ 的固定小上界，最后再要求 $\nu<\alpha_1/4$。对同倍率的一组不同小壁，以上各界都允许只改固定倍数。
