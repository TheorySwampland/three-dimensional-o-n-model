# 无柱界的短距热差与一荷谱和

**研究推导，待复核。** 在[两种磁场共同列](family.md#一列上的全部剂量)上保留[几乎处处的同号点裂](../../../ising-to-o-n/work/xy-cft/kelvin/orbit.md#伸缩不变概率的非高斯样本与同号点裂)结论。以下使用同一临界单位，记 $D=3-y$，$1<q<y<3/2$，$0\le t_1<t_2\le L$，$\delta=t_2-t_1$。**不加柱条件**。

## 结论

写 $H(x,x';z)=\langle Z(x)Z(x')\bar U(z)\rangle_0$。对 $r>0$ 有
$$
   \boxed{\qquad
       0\le G_{t_1}(r)-G_{t_2}(r)
                 \lesssim_{\epsilon,L} \delta^{q/D-\epsilon},
       \qquad
       \lim_{r\downarrow0}\big(G_{t_1}(r)-G_{t_2}(r)\big)=0 .
        \qquad}                                                     \tag{1}
$$
后一极限一致于所列剂量。这里不乘任何 $r^q$ 小因子。对 $0<r\le1$，
$$
  \boxed{\qquad
       0\le K_{t_1}(r)-K_{t_2}(r)
                \lesssim_{\epsilon,L}
                       \delta^{y/D-\epsilon}\,r^{-y-\epsilon} .
       \qquad}                                                       \tag{2}
$$
$\epsilon>0$ 可任意小。因此**两种**热差都在局部 $L^2$ 中，上式也控制真二荷的局部 $L^2$ 差。真二荷单独的临界核不在该空间内。固定紧盒内全体同类磁窗矩及其带标记轨迹的测度差，剂量模分别可取 (1)、(2) 中的幂。混合一、二荷只取较小幂。这改进了[整空间升温 (1)](warm.md#全部半径的窗口)在共同极限列上的平方根幂。

将一荷旋转正谱写成 $4\pi r G_t(r)=\int e^{-rM}\,d\rho_t(M)$，可由[径向正谱](../../../ising-to-o-n/work/non-gaussianity/selection/return.md#谱与密度的幂次)或标量重构取得。则
$$
                  \int e^{-rM}d(\rho_{t_1}-\rho_{t_2})(M)
                            =o(r) .                                 \tag{3}
$$
若有号差的一阶绝对矩有限，其总质量、一阶矩同时为零。即使不作可积性假设，只要两核有变化，就不可能质量谱之差沿质量轴至多一次变号。事实上若以 $a$ 为分界，乘 $e^{ar}$ 后与其 $2r$ 值相减，积分核
$$
                 e^{-r(M-a)}-e^{-2r(M-a)}
$$
在 $a$ 两侧异号。由 (3) 除以 $r$ 后趋零，Fatou 迫使 $a$ 以外的差消失，再由 (3) 去掉原子。这一结论允许两张谱各自有无穷总质量。

## 一荷的同号两端

先从临界改到稍热图，或由一张齐次热图再升温。两图耦合差至多 $\delta/\Gamma_R$。对两枚普通磁腿，将[单桥的正损失 (6)](../thermal/window.md#一条迹在远面和内盒的费用)用在半径 $MR$，$M\ge4$，$x,x'$ 的物理位置均在 $Q_{M/4}$。退出部分至多 $6 g_{\lfloor c MR\rfloor}$，其余每步按 $C_L \delta/\Gamma_R$ 支付。每点访问次数的积分至多常数乘原格的临界 $H$。除以 $g_R$ 再过格距极限得
$$
         0\le G_{t_1}(|x-x'|)-G_{t_2}(|x-x'|)
              \lesssim G_0(cM)+
                  \delta\int_{Q_M} H(x,x';z)\,dz .                  \tag{4}
$$
同一上界也控制此桥全变差的上极限。$H$ 前的换算因子 $R^3 b_R/\Gamma_R$ 有界。为处理 $z$ 贴近两端，记 $u=\min(|z-x|,|z-x'|)$。按[逐腿反射 (1)](../../../ising-to-o-n/work/large-charge/pointmirror.md#荷二三点的逐腿反射与两盒乘积的无对数矩界)，
$$
       H(x,x';z)\lesssim K_0(cu)^{1/2} G_0(cu).
$$
在原格 $u\le1$ 时，按[两种历史 (4)](quadrupole.md#先用二荷和选根)相应上界可用 $C(u+1/R)^{-2\sigma}$，$2\sigma<3$。有重合点时 $H$ 的原格值至多一，这价格仍足。故 (4) 的积分可按去掉近点后再恢复。由[双向指数](quadrupole.md#同时读两种增长与返回)，大 $M$ 的积分一致至多 $C_\epsilon M^{3-y-q+\epsilon}$，因为 $y+q<3$。取 $M\asymp\delta^{-1/D}$，调小幂损失，即得 (1) 首式。若 $|x-x'|>M/4$，直接用 $G_0(M/4)$ 即可。

关键是对每个固定 $z\ne0$，
$$
                      H(0,re_1;z)\longrightarrow0
                                     \qquad(r\downarrow0).          \tag{5}
$$
在 $0,z$ 之间取一张固定坐标镜面，将 $U(z)$ 与另两标签分隔。真二荷反射范数有限。另一个因子是临界**同号**两点的反射向量范数，趋零由[不变概率上的点裂](../../../ising-to-o-n/work/xy-cft/kelvin/orbit.md#伸缩不变概率的非高斯样本与同号点裂)。所用平移表投到普通磁律确为倍率二不变概率，根为其中非高斯样本，可在选根时加入此满测度要求。若从[零散柱表](dose.md#共同选列)选根也一样。此步骤只在初始临界图使用，故在 (4) 中由 Ginibre 统一覆盖全部实际热态。以 $x=0,x'=re_1$，先固定 $M$，由可积上盖及 (5)，积分趋零。再令 $M\to\infty$，得 (1) 后式。故两温度的分离一荷二点之差连续延到碰撞值零，这和原格恒等的同点值相容。

## 真二荷先留一个时间标记

取 $0<s\le1$，$S=Q_{\lceil 2sR\rceil}$，$\ell$ 为单圈在 $S$ 的实际时间，$\nu$ 为较低温的单圈强度。仍令 $M\ge16$，$l$ 为该圈逐步正损失，留盒时 $l\le C_L\delta N(Q_{MR})/\Gamma_R$。按[根闭迹六面及步数 (3)](warm.md#六面与步数)，
$$
          \int \ell l\,d\nu
             \lesssim |S|\left(
                b_{\lfloor cMR\rfloor}+
                      \delta Y_{\lceil CM R\rceil}/\Gamma_R\right).
$$
记 $\Gamma_s'=\Gamma_{\lceil sR\rceil}$。从[盒和的双向指数](family.md#以同一批过去标志读热态)，取 $M\asymp_L\max(16,\delta^{-1/D})$，有
$$
           \limsup_R\int (\ell/\Gamma_s')\, l\,d\nu
                 \lesssim_{\epsilon,L}
                         s^{y-\epsilon}\delta^{y/D-\epsilon}.        \tag{6}
$$
确实 $|S|/\Gamma_s'$ 的价格在 $\Gamma_R/R^3$ 下为 $s^{y+o(1)}$，而括号内除同一量可用 $M^{-y+o(1)}+\delta M^{3-2y+o(1)}$，两项有相同幂。对任意固定 $k\ge2$，用[单圈时间高矩 (1)](../../../ising-to-o-n/work/xy-cft/winding/mass.md#单圈总时间的末尺度矩与二荷-wick-误差)，在 $(\ell/\Gamma_s')d\nu$ 上作 Hölder，将 (6) 改为
$$
        \limsup_R\int (\ell/\Gamma_s')^k\,l\,d\nu
                 \lesssim_{\epsilon,k,L}
                          s^{y-\epsilon}\delta^{y/D-\epsilon}.       \tag{7}
$$
只需先取略小的损失，再用充分高、固定的矩。对固定紧盒，取 $s=1$ 或固定倍，用[逐轨迹删减](warm.md#一圈只须先抽一处根)，其余磁词用上盖，得纯真二荷的任意窗口结论。混合词另需桥的损失 (4)，桥的高次时间由同页所引[普通桥时间](../../../ising-to-o-n/work/xy-cft/drift/axial.md#各阶时间的常数)给出。全变差先取有限图再耗尽，格距上极限的表述不要求轨迹在某个拓扑下已有弱极限。

取 $k=2$，由[两次时间切口 (1)](response.md#大圈的有界检验)，$K_{t_1}-K_{t_2}$ 在 $Q_{2s}\times Q_{2s}$ 的积分不超过常数乘 (7) 右边再乘 $(\lim_R\Gamma_s'/\Gamma_R)^2$。写
$$
     W_s(u)=s^{2y}\left[K_{t_1}(su)-K_{t_2}(su)\right],
                \qquad 1/2\le u\le 2.
$$
由于窗协方差差核非负且径向，得到
$$
            \int_{1/2}^2 W_s(u)\,du
                  \lesssim_{\epsilon,L}
                         s^{y-\epsilon}\delta^{y/D-\epsilon}.
$$
另一方面每个固定阶 $m$ 的 $\partial_u^m W_s$ 在同区间上至多 $C_{m,\epsilon}s^{-\epsilon}$，按轴向正谱用 $s/4$ 处的临界核即可。从积分插值到 $u=1$，用支在长度 $h$ 上的光滑平均核消去 $1,\ldots,m-1$ 次矩，误差为 $O(h^m s^{-\epsilon})$，主项至多为积分上界乘 $C_m/h$。取 $h$ 为 $s\min(1,\delta)$ 的充分小正幂再取大 $m$，得到 (2)。

同理 (2) 在任意固定有限正距紧区间保留所列剂量幂，常数允许依赖区间。两端的空间指数均来自临界表，未用整个温变过程有幂律或有隙。
