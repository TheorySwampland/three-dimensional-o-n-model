# 非磁物理荷的两端真壁分布与小尺度振幅

**研究推导，待复核。** 取三维临界最近邻自由 XY 的一份伸缩不动磁聚点 $P$，固定给出它的格距列、物理单位内的格数 $N$ 及自由超滤。假设有出现的非平凡物理荷 $\chi$，取[单重正底层](../fixed/cone.md)的单位向量 $v_\chi$，径向能量为 $d$。取 $V,\bar V$ 为 $v_\chi,v_{\bar\chi}$ 对应的[物理标量](../fixed/fusion.md)。本页论证直接在**原格壁**上进行，对壁读数没有共形性假设。

## 两端

写 $p$ 为全格自由律，$S_{r,z}$ 为 $z+Q_r$ 的边界真角，$Q_r$ 是最大模格盒，长度用物理单位，中心取最近格点。省去 $z$ 表中心零。记 $u_{r,z},v_{r,z}$ 是删去穿过相应四倍盒、二分之一盒的边后，壁边缘相对 $p$ 的密度。按[同点两权及三壁上盖](../smoothing/collar.md#两次拆边的同点相乘)和[自由盒的一致绝对连续](../smoothing/box.md#定理)，有
$$
    u,v\ge c,\qquad E_p u=E_p v=1,\qquad E_p uv\le C,
               \qquad\{u\}\ \text{一致可积}.                         \tag{1}
$$
使用 $v$ 作删边权时总带有壁半径下标。

在原格放 $Z_\epsilon(z)$ 及 $\bar Z_\epsilon(y)$，分别为 $V(z),\bar V(y)$ 的[非负整数切口](../fixed/bright.md#各个物理荷的真壁读数)，含 $\epsilon^{-d}$，各位置用共同模板平移。可用两份互为伴随的制备，远点沿第三格轴 $e_3$ 方向，置 $Y=L^{2d}\bar Z_\epsilon(Le_3)$。令
$$
 \begin{aligned}
       F_{r,z}&=r^d E_p[Z_\epsilon(z)\mid S_{r,z}],&
       G_r&=r^{-d}E_p[Y\mid S_r],\\
       d\mu_r&=F_r G_r\,dp,&
       d\Pi_{s,z;R}&=(R/s)^d F_{s,z}G_R\,dp .
 \end{aligned}                                                      \tag{2}
$$
$\mu_r$ 只需读一张壁，$\Pi$ 允许读两壁之间的任意角。取 $Q_s(z)$ 严格在 $Q_R$ 内。以下 $o(1)$ 及极限依次是沿超滤送格距、$\epsilon\downarrow0$、$L\to\infty$，可全取自由超滤。每次只用固定的有限几何表。允许每份原格自己选择阈值、事件或有界测试。

在这个意义下有
$$
 \begin{gathered}
        0\le F_{r,z}\le C v_{r,z},\qquad 0\le G_r\le C u_r,
     \qquad E_p F_{r,z}+E_p G_r=o(1),\\
        \mu_r(1)=1+o(1),\qquad
             \Pi_{s,z;R}(1)=1+o(1).                                \tag{3}
 \end{gathered}
$$
上界指比值的格上本质上确界的迭代上极限。各常数只看 $P,\chi$ 和原格上盖。确实给 $F$ 取 $r/16$ 的内壁，使用[整壁制备 (5)](../fixed/board.md#从真空一腿到整张原格壁)和[一步截断 (1)](../stress/trim.md#一步截断)的两次切盒，后一次仍在 $r/2$，外层改为全格。$G$ 的上盖是[远点的内壁强对偶界 (6)](exterior.md#作为内壁上的强对偶界)。两个一阶小量在固定 $\epsilon,L$ 时已成立，因为非平凡荷的单次制备有零真空均值。两壁及一壁的分隔把总质量还原为真实切口的两点配对。按[真空热板 (2)](../fixed/board.md#结论)和[初级变换](../copy/covariant.md)，点极限给 $L^{2d}|Le_3-z|^{-2d}$，最后趋于一。因此 $\mu_r$ 虽有质量一，却落在 $F_r,G_r$ 都发散的地方。譬如对固定 $M$，$\mu_r(F_r\le M)\le M E_p G_r$。

## 移动一个端点

用 $\Pi^{\rm in},\Pi^{\rm out}$ 表两张壁的边缘，内壁按格点平移搬回中心。对 $|z|_\infty\le R/256$，有
$$
 \boxed{\quad
       \|\Pi^{\rm in}_{s,z;R}-\mu_s\|_{\rm TV}=o(1),\qquad
       \|\Pi^{\rm out}_{s,z;R}-\mu_R\|_{\rm TV}
                          \le C |z|/R+o(1).
       \quad}                                                       \tag{4}
$$
当 $z=0$ 两式逐格精确，第二式取 $o(1)=0$。确实最近邻分隔和塔式给出未移回的内壁边缘为 $s^{-d}F_{s,z} E_p[Y\mid S_{s,z}]\,dp$，外壁边缘为 $R^d E_p[Z_\epsilon(z)\mid S_R]G_R\,dp$。对内壁用[远点强对偶 (6)](exterior.md#作为内壁上的强对偶界)，将 $Y$ 移回中心后的远点位置改成 $Le_3$，常数归一之比为 $1+O(|z|/L)$。配对测试 $F_s B$，$|B|\le1$，按 (1)、(3) 有 $E_p[u_s|F_s B|]\le C$，所以允许逐格变动。远点的方向也可变动，所取极限相同。

对外壁，只要证明
$$
         \limsup m_{\lfloor RN\rfloor}
                 (Z_\epsilon(z)-Z_\epsilon(0))
                                         \le C |z| R^{-d-1},       \tag{5}
$$
其中 $m_l(A)=E^{\rm free}_{Q_{4l}}|E_p[A\mid \partial Q_l]|$ 使用格点长度。取 $r=16|z|_\infty>0$，先在以各端为心的 $r/8$ 壁投影，再在各自的四倍小盒处切开，得该差的 $m_{\lfloor rN\rfloor}$ 至多 $C r^{-d}$。这里分别估两项，切口不要求同时存在。单镜取第三轴法向，镜距 $h\in[2r,R]$。在固定 $r,R$，令格距再令 $\epsilon$ 趋零，该差的反射范数至多 $C |z| h^{-d-1}$。事实上在原格时间法向位移改变热步长度，切向位移给空间平移，取极限后比较的是 $e^{-hH}V(0)\Omega$ 和 $U(z_\perp)e^{-(h-z_3)H}V(0)\Omega$，按核的次序也可同取伴随场。其三方向导数由[物理正谱](../cofinal/family.md)及 $\|e^{-aH}V(0)\Omega\|=(2a)^{-d}$ 上盖为 $C h^{-d-1}$。镜距可逐格取极大值，因为沿任一趋向正数的镜距列，先固定 $\epsilon$ 使用强代表和热步，再正隙内一致缩点，都得到上述极限。给[单镜传递 (11)](../screen/crossbox.md#任意幂的传递)取 $\alpha=d+2$ 便有 (5)。乘 $R^d$，按 (3) 用 $G_R$ 检验即证 (4)。

## 互斥与振幅比

固定 $0<\delta\le1/256$ 和 $0<s<\delta R/100$，在 $|z|_\infty\le\delta R$ 中排 $n\ge c(\delta R/s)^3$ 个中心 $z_i$，两两最大模间距至少 $32s$。简写 $F_i=F_{s,z_i}$，$\Pi_i=\Pi_{s,z_i;R}$。在先均匀选 $i$、再用 $\Pi_i$ 取样的联合律下，记作 $\mathbb Q$，归一化只差 $1+o(1)$。那么对于任意 $\lambda>0$，
$$
 \boxed{\quad
   \mathbb Q\{F_i\le\lambda F_R\}
             \le \frac{\lambda}{n}(R/s)^d+o(1)
             \le C\lambda\delta^{-3}(s/R)^{3-d}+o(1).
   \quad}                                                           \tag{6}
$$
这同时给出一个含阈值的分布比较。对于任意逐格选择的 $M\ge0$ 有
$$
      \mu_R\{F_R>M\}
          \le\mu_s\{F_s>\lambda M\}
                     +C\delta+C\lambda\delta^{-3}(s/R)^{3-d}+o(1).  \tag{7}
$$

证明只需一次三壁上盖。令 $A_i=\{F_i>1\}$。由 (1)、(3)，
$$
       E_p[u_{s,z_i} F_i]\le C,\qquad
       E_p[u_{s,z_i}\mathbf1_{A_i}]=o(1),\qquad
       E_p[v_R G_R]\le C.
$$
第二式用 $p(A_i)=o(1)$ 和外删的一致可积性。对 $j\ne i$，在全格同时删掉两个小盒的外切口及母盒的内切口。按[三壁比较 (3)](../smoothing/collar.md#环带和估计)，三张真壁联合密度由 $C u_{s,z_i}u_{s,z_j} v_R$ 控制，相对各自边缘的独立积。因此 $\Pi_i(A_j)=o(1)$，而 $\Pi_i(A_i^c)\le(R/s)^d E_p G_R=o(1)$。这一步先固定 $s,R,\delta$，未取增长盒数与格距的联合极限。

由此 (6) 左侧可限于 $A_i^*=A_i\setminus\bigcup_{j\ne i} A_j$，只损失 $o(1)$。在所求事件上将 $F_i$ 换为 $\lambda F_R$，原格上各 $A_i^*$ 互斥，故
$$
   \frac1n\sum_i E_p[(R/s)^d F_i G_R
              \mathbf1_{A_i^*}\mathbf1_{\{F_i\le\lambda F_R\}}]
      \le \frac{\lambda}{n}(R/s)^d E_p[F_R G_R] .
$$
这就给出 (6)。在 $F_R>M$ 且 $F_i>\lambda F_R$ 时必有 $F_i>\lambda M$，将 (4) 用于两端即得 (7)。

当 $d<3$，取固定小 $\delta$ 后再取 $s/R$ 足够小，(6) 迫使向内的振幅比超过任意预定数，(7) 也可使两个加性误差任意小。这里尚不能以不动场的伸缩性把两份**原格**振幅分布认成同一份。它们在各自概率下都逃向无穷，(7) 对数尺度上的宽度也没有自动上界。
