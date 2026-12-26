# 去掉四点累加中任意共同位移的转动项

**原格定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。取[实际中心化四点累加](offset.md)的 $T^\circ(L,U)$、$C_R$、$d(R)$、$b_R$、$b_*$ 和 $D_0\Subset D^\circ$。现允许任意共同位移，特别可沿真过去的法向。使用[格上的定量旋转](rotation.md)。区间只要求左端为[普通增长纪录](record.md#纪录及原格试验)或在其固定倍数内，不要求其后仍是纪录。

## 结论

固定 $1<p<3/2$，要求候选维数在一个固定紧区间内且 $\sup_R d(R)\le p/2$。写
$$
         A_R^{\rm max}=\max_{1\le s\le R}(s/R)^{p/2}a_s .
$$
左端只需 $A_L^{\rm max}\le C_0 a_L$。右端 $U>L$ 任意。对于充分小的三维向量 $u$，令
$$
  \tau_u T(X,Y)= T(X+u,Y+\vartheta u)\big|_{D_0^2\times D_0^2},
$$
每一对中的两点都同时平移。第二侧在自己的表中加 $\vartheta u$ 正好使实际四点都加 $u$。有固定 $\zeta>0$ 使
$$
   \boxed{\quad
       \left\|(\tau_u-\tau_0)T^\circ(L,U)
        +(e_2\cdot u)
             \left[(b_U/b_*)^4 C_U-(b_L/b_*)^4 C_L\right]\right\|_1
                                  \le C L^{-\zeta}.
          \quad}                                                    \tag{1}
$$
特别在 $u\perp e_2$ 时，**全部奇异值之和**至多 $C L^{-\zeta}$，无区间长度损失。任取支在同一位移小球的概率 $\mu$，若 $\int e_2\cdot u\,d\mu=0$，则也有
$$
       \left\|\int\tau_u T^\circ(L,U)\,d\mu(u)
                                -\tau_0 T^\circ(L,U)\right\|_1
                                  \le C L^{-\zeta}.
$$
此处的 $\tau_0$ 是向内域限制。此结果没有给出共同位移保持不变的那部分的累加上界。

## 逐行角项的迹范数

令 $\mathcal E_d$ 为[伸缩响应](offset.md#用共同平移得到伸缩响应)，对任意反对称实矩阵 $H$，在四个**实际位置**的核上定义
$$
                 \mathcal J_H=\sum_i(Hx_i)\cdot\nabla_i.
$$
即在 $X,Y$ 上分别用 $H,\vartheta H\vartheta$。若 $\|H\|\le1$，则在 $D_0$ 的一个固定稍大邻域内，有
$$
     \boxed{\qquad
        (a_R/A_R^{\rm max})^4 \,\|\mathcal J_H C_R\|_1
                                         \le C R^{-\zeta}.
           \qquad}                                                  \tag{2}
$$
这一式对全部整数半径成立。

记 $\lambda=(a_R/A_R^{\rm max})^4\le1$。先作充分小的有限转动 $Q$，$Q^* C_R$ 在两侧分别取 $QX,\vartheta Q\vartheta Y$，仍在离真过去有固定间隙的几何中工作。由[四点恢复旋转 (2)](rotation.md#结论)以及同一 $p$ 的二点版本，对所有实际点距至少 $R^{-\epsilon}$ 的物理位置，有
$$
                 \lambda |Q^* C_R-C_R|\le C R^{-c}.
$$
确实未中心化项直接用四点。被减掉的两组均值之积各含一对磁点，单项在 $A_R^{\rm max}$ 单位下至多为 $C R^{3\epsilon}$，用[轴向上界](../../infrared/scale.md#自由态与两个方向的反射)即可。先固定旋转幂次再缩小 $\epsilon$，乘积误差仍有正幂。其余位置只可能同侧两点接近，测度至多 $C R^{-3\epsilon}$，由[中心化预测向量 (2)](paired.md#真过去前的向量)使 $C_R$ 和其转动均有常数上界。故在整个区域有
$$
                        \lambda\|Q^* C_R-C_R\|_{\rm HS}
                                            \le C R^{-c'} .
$$

两种核都可用两侧的条件向量相乘，向量的一阶 Sobolev 范数一致有界，转动只改坐标。将每对点的六个坐标各等分 $N$ 档，再取格块均值，迹范数损失至多 $C/N$。压缩后从 Hilbert–Schmidt 范数转迹范数至多付 $N^3$。取 $N\asymp R^{c'/4}$ 得
$$
                         \lambda\|Q^* C_R-C_R\|_1\le C R^{-c'/4}.
                                                                    \tag{3}
$$

取 $Q_t=\exp(tH)$，$1/R\le |t|\le c_1$。在迹范数下有
$$
          \left\|\frac{Q_t^* C_R-C_R}{t}-\mathcal J_H C_R\right\|_1
                         \le C(1+\log R)^C |t|^{1/2}.               \tag{4}
$$
对[插值条件向量](paired.md#实位置插值)先作 Hilbert–Schmidt 估计。对内距不超过 $C_2|t|$ 时，沿转动积分梯度，转动保持对内距，梯度在这一部分的平方积分至多 $C(1+\log R)^C |t|$。在其余区域沿路径比较梯度，所经相邻格胞的梯度变化均由[二次格差](paired.md#真过去前的向量)控制，累计至多 $C(1+\log R)^C |t|/|x-y|^2$，$x,y$ 为同侧这对位置。该界平方积分仍至多 $C(1+\log R)^C |t|$。速度变化只付 $O(|t|)$ 乘全梯度范数。两侧都如此处理并相乘得 (4)。取 $|t|=R^{-c'/8}$，必要时先缩小 $c'$，由 (3) 和 (4) 得 (2)。

## 在一整段中消去

对 $L\le R\le U$ 有
$$
                     A_R^{\rm max}\le C b_*/w(R).
$$
确实对 $L\le s\le R$ 由 $w(R)/w(s)\le(R/s)^{p/2}$ 直接得到。对 $s<L$ 使用 $A_L^{\rm max}\le C_0 a_L$，再从 $L$ 推到 $R$。故 (2) 在乘 $(b_R/b_*)^4$ 而非 $\lambda$ 时仍成立，常数只变固定倍。

由[实际一格的配对 (3)](offset.md#实际格点的一阶配对)，$B_R^\circ$ 与 $-\mathcal K C_R$ 只有可和的幂次误差，此处按 $1/R$ 求和。取 $u$ 的各分量为 $1/R$ 的整数倍。$\tau_u C_R=\tau_0 C_R$ 由实际四点共同平移，弱导数也保持。按位置展开 $\mathcal K$ 得
$$
    (\tau_u-\tau_0)\mathcal K C_R
      =2(e\cdot u)\mathcal E_{d(R)} C_R
         +2\mathcal J_{u e^{\mathsf T}-e u^{\mathsf T}} C_R
         +\sum_i(2(e\cdot u)u-|u|^2 e)\cdot\nabla_i C_R ,
                   \qquad e=e_2 .
$$
最后一项是常向量的共同平移响应，各轴都由[整格平移及一步 Taylor](offset.md#用共同平移得到伸缩响应)给出 $O(R^{-1/2}(1+\log R)^C)$ 迹范数上界，沿第一轴在第二侧取相反的表内位移。$u$ 换成任意实位置只再付同阶误差。中间角项用 (2)，第一项按同一文的伸缩比较望远镜相加即得 (1)，可缩小 $\zeta$。
