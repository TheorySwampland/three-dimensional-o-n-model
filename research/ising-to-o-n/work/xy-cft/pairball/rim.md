# 外楔交在磁一次半径的边缘留有幂级份额

**条件定理，研究推导待复核。** 取[一次半径的实时间提升](lift.md)的 W、H、单盒检验 (P)、磁四点共形及符号，令 $u(z)$ 为[外楔交的解析嵌入](../atlas/causal.md#有方向的嵌入)，$a=(\lambda-2)/2\in[1/2,\Delta)$。不要求四点自旋二初级取到维数三。

存在 $c>0,\ T_0>0$ 使对 $T\ge T_0,\ \tau\in\mathbb R$，
$$
 \boxed{\qquad
     \|u(\tau+iT)\|
            \ge c\left(\frac{T}{T+|\tau|}\right)^{1/2}
                       (T+|\tau|)^{-a-\Delta} .
      \qquad}                                                       \tag{1}
$$
对[真实内截锥](../atlas/limit.md)的同一读数亦然。特别是外楔交半径 $\widehat R$ 不能在全部磁一次上满足某个 $\rho<1$ 的一致缩短
$$
     J\mathbf1_{[0,r]}(R_1)\mathcal K_1
                    \subset\mathbf1_{[0,\rho r]}(\widehat R)\mathcal K
                   \qquad(r>0).
$$
这排除了[形状模型的紧内段版本](../pairsector/model.md#改变平均形状)。此处 $J$ 为一次嵌入。下界仍允许 $\|u(iT)\|\to0$，没有取得[整锥的非零标准份额](../atlas/spectrum.md)。

## 一次向量与外部实测试

记 $\zeta=T-i\tau,\ L=|\zeta|$。光面上的位置写成 $x=(0,v,Y)$，限制 $Y$ 在零的一个固定小邻域，设 $r_Y=\sqrt{1-Y^2}$。在一次半径坐标用
$$
      h_{\zeta,Y}(r)=r^{-d}(r/r_Y)^{-\zeta}\mathbf1_{r\ge r_Y},
             \qquad d=\Delta-1/2.
$$
取非负实光滑权 $k(Y)$，积分一，支在上述小邻域。令 $F_L(v)$ 为积分一的非负光滑窗，取固定形状，支在
$$
                  -1-2\kappa/L<v<-1-\kappa/L
$$
其中 $\kappa>0$ 是充分小的固定数。按[提升式 (3)](lift.md#磁一次向量的半径)，用 $k(Y)F'_L(v) h_{\zeta,Y}(r)$ 和 $dv\,dY\,r^{2d-1}dr$ 涂抹 $B_r(x)$。分别取 $h$ 的实部及虚部，所得向量记作 $\xi_1,\xi_2$。这里用光向导数使 $dp/p$ 范数有限。

设 $\mathcal N_1$ 为[外楔交](../action/moment.md)，$E(\mathcal A)$ 表自伴元素作用于真空的闭实空间。对任意 $\eta\in E(\mathcal N_1')$，
$$
        \left|\Im\langle\eta,\xi_i\rangle\right|
             \le C L T^{-1/2}\|u(\tau+iT)\|\,\|\eta\| .
                                                                    \tag{2}
$$
事实上在 $\widehat R\le r_Y$ 上，两枚向量都在 $E(\mathcal N_1)$。对这部分施加 $e^{ip(Y^2+\widehat R^2)}$，由 $v<-1$ 仍只见负半轴上的实 $v$ 窗，重数向量按[楔模共轭](../atlas/limit.md#不必选择子列)为实，故在右楔实空间内。具体地，$V_t$ 在 $p$ 代入 $e^{-t}p$，向上走到 $i\pi$ 时取负频率，与楔共轭相合，中间因 $v+Y^2+\widehat R^2<0$ 可用下半平面 Fourier 延拓。光滑导数窗在零频消失，在大频按任意负幂衰减，故整条闭带可取 Hilbert 空间边值。由 $\mathcal N_1=e^{-i\widehat Q}M(W)e^{i\widehat Q}$ 即得。另一方面，在 $x'=\log\widehat R>\log r_Y$ 上，按[解析嵌入 (5)](../atlas/causal.md#有方向的嵌入)，未拆实虚部的径向像恰为
$$
                e^{-\zeta(x'-\log r_Y)}u(\tau+iT).
$$
在端点用半轴阶梯函数时，由同阈值的谱序或平方范数逼近可用同一式。取实部、虚部在上述重数共轭下均为收缩，故每份在该半轴的范数至多 $\|u(\tau+iT)\|/\sqrt{2T}$。$F'_L$ 的 Fourier 变换在 $dp/p$ 中范数为常数乘 $L$，得到 (2)。

## 两个贴在锥外的小窗

用 $(u,v,Y)$ 坐标，设置开区域
$$
                  \mathcal O=\{u<0,\ v>-Y^2/(1-u)\} .
$$
有 $M(\mathcal O)\subset\mathcal N_1'$。确实 $\mathcal O$ 是仿射 $l\le Y^2$ 的各个反楔之并，取 $l=2tY-t^2$ 时反楔为 $u<0,\ v>-2tY+(1-u)t^2$，对 $t$ 取下确界即得。测试可在紧覆盖下分割。

在 $\mathcal O$ 选两个彼此严格类空的实窗 $f_L(y),g_L(z)$，非负，积分一，中心沿着两条不同的锥面母线。对 $i=y,z$ 用坐标
$$
     i=(-s_i,-(1+s_i)t_i^2+h_i,(1+s_i)t_i),\qquad
       |s_i-1|<c_0,\quad
       \kappa/L<h_i<2\kappa/L,\quad
       |t_i-\sigma_i|<\kappa L^{-1/2},\qquad
          \sigma_y=1,\ \sigma_z=-1 ,
$$
取固定光滑缩放形状。$c_0$ 为充分小的固定常数。令 $\epsilon$ 为沿 $v$ 的零向量，$D=\partial_{v_z}$，取
$$
                      \eta_L=\phi(f_L) O_\epsilon(g_L).
$$
由[局域二磁向量](lift.md#一枚局域的二磁向量)，$\eta_L\in E(\mathcal N_1')$，而且
$$
                   \|\eta_L\|\le C L^{\Delta+a+2}.                \tag{3}
$$
为证后者，先将 $z$ 窗的母线用固定平移及零向旋转变为 $u$ 轴，$\partial_v$ 保持。新横向坐标是 $(1+s_z)(t_z-\sigma_z)$，新 $v$ 是 $h_z-(1+s_z)(t_z-\sigma_z)^2$。再用
$(u,v,Y)\mapsto (u,L^{-1}v,L^{-1/2}Y)$ 从固定紧窗送到这只窗，其为共同伸缩 $L^{-1/2}$ 与推进的乘积。伸缩维数给向量范数因子 $L^{\lambda/2}$，两份 $v$ 指标再给至多 $L$。同时物理能量的任意固定阶只损失相应的 $L$ 幂，因为变换的动量矩阵至多 $CL$，平移谱在正能锥。故对任意固定整数 $N\ge0$，
$$
           \|(1+H_0/L)^N O_\epsilon(g_L)\|\le C_N L^{a+2} .
$$
对 $f_L$ 有 $\|\partial_t^n f_L\|_1\le C_n L^n$。按宽 $L$ 的能量带 $\Pi_j$ 用[磁点上界 (3)](../modular/local.md#两端留白)，分部积分得
$$
      \|\Pi_i\phi(f_L)\Pi_j\|
          \le C_N L^\Delta(1+i+j)^\Delta(1+|i-j|)^{-N}.
$$
两边求和即得 (3)。

## 简单根的位置

沿用[提升的公式 (4)](lift.md#一次提升的公式)中的 $A,D_y^*,D_z^*$。对所取实点都是两两类空，$x$ 的时间最大。在 $v=-1,\ r=r_Y,\ h_i=0$ 有
$$
 \begin{split}
    D_i^*&=(1+s_i)(1-2Yt_i+t_i^2),\\
    D_y^*D_z^*-r_Y^2s_{yz}
         &=(1+s_y)(1+s_z)[1-Y(t_y+t_z)+t_yt_z]^2 .
 \end{split}                                                       \tag{4}
$$
所以在 $t_i=\sigma_i$ 时，整段 $Y$ 都恰好落在 $A=1$ 上。若 $s_y=s_z=1,\ Y=0$，则 $r=1$ 是小根，大根为三，且该小根上
$$
                   \partial_r A=1,\quad
                   \partial_v A=1/2,\quad
                   D A=-1/4,\quad \partial_{h_y}A=-1/4 .
$$
由连续性，支撑取足够小，上述偏导保留符号且模有正下界。$A=1$ 对 $r$ 有两个相隔固定正距离的简单正根 $r_-<r_+$，$A>1$ 只在根之间。由 (4) 及 $v<-1,\ h_i>0$，
$$
      0<c_1\frac{\kappa}{L}
          \le l_-:=\log(r_-/r_Y)
          \le C_1\frac{\kappa}{L},\qquad
         l_+:=\log(r_+/r_Y)\ge c_2>0.                               \tag{5}
$$
这里用到 (4) 中的平方，故 $t_i$ 的偏离只损失 $O(\kappa^2/L)$。同时 $\partial_v l_-<0,\ D l_->0$，均远离零。

## 跳跃读数

考虑虚部在径向的复线性测试，即用 $\xi_1,\xi_2$ 得到
$$
            \mathcal J=
               \Im\langle\eta_L,\xi_1\rangle
                     +i\Im\langle\eta_L,\xi_2\rangle .
$$
断言
$$
                        |\mathcal J|\ge c L^{5/2}.                  \tag{6}
$$
对 $l=\log(r/r_Y)$，先积分
$$
              I=\int_0^\infty e^{-\zeta l}r^d\,\Im L_r\,dl
$$
其中 $L_r$ 是[提升的标量核](lift.md#一次提升的公式)。积分支撑在 $[l_-,l_+]$，小根处密度为 $(l-l_-)^{-1/2}$ 乘严格正的光滑函数，大根处也为负半次幂乘光滑函数。两根间远离端点的部分光滑，来自超几何方程在 $A>1$ 的实边。全部光滑因子在上述点表紧集内有一致的任意固定阶导数界。实边微分可在积分之后进行。严格地，先把 $r$ 测试取光滑紧支，在两根间及其邻域保持原状，再在 $r_Y$ 附近及无穷端按 (3) 所用的向量范数逼近。由 (5) 这些改动所在处虚部恒为零。固定 $L$ 时 (5) 还给出正的邻域，足够取 $\partial_v,D$ 微分。

在小根处设 $t=l-l_-$，对 $t^{-1/2}$ 的 Laplace 积分得到
$$
           I=e^{-\zeta l_-}\big[C_-(x,y,z)\zeta^{-1/2}
                           +O(L^{-3/2})\big]+O(e^{-c_3 T}L^{-1/2}),
                                                                    \tag{7}
$$
$C_-$ 实且有严格正下界。前一括号内的误差可保持三阶参数微分，后一误差每次微分至多多付 $L$。为看一致性，取固定小端段截断，把首项积分延到无穷，余下的 $t^{1/2}$ 乘光滑因子在 $t\le L^{-1}$ 直接积分，其余分部积分两次。大根端在距根 $L^{-1}$ 内同样直接积，其余分部一次即可，整个支撑上 $l\ge c_3>0$。对参数微分时先把所取端点移至零，中段可反复分部。因而 (7) 适用于 $|\tau|\gg T$。

将 $F'_L$ 的导数移到 $I$ 所在核上，使用[三点式 (4)](lift.md#一次提升的公式)。在 $\partial_v D^2 I$ 中，三次导数全落在小根指数上给出
$$
            -\zeta^{5/2} e^{-\zeta l_-}
                  C_-(\partial_v l_-)(D l_-)^2.
$$
其余项连同低阶导数及大根项至多
$C L^{5/2}(L^{-1}+e^{-c_3T})$。式 (5) 使 $|\zeta l_-|\le C_1\kappa$，故对足够小的固定 $\kappa$，去掉共同的 $\zeta^{5/2}$ 和固定实系数后，首项实部有一致正下界。所有剩余窗非负且积分一，故增大 $T_0$ 得 (6)。

结合 (2)、(3)、(6) 得
$\|u(\tau+iT)\|\ge c\sqrt{T}L^{-1/2-a-\Delta}$，即 (1)。[内外谱序](../action/moment.md#两个二次矩的谱序)应用于同一径向指数窗，给出内截锥的下界。若有一致缩短，则 $x'=\log r>0$ 的指数窗经 $J$ 后在 $\widehat R>1$ 的部分，只能来自 $x'>\log(1/\rho)$ 的输入，给 $\|u(iT)\|\le\rho^T$，与 (1) 矛盾。
