# 平方可积窗的磁通源

**研究推导，待复核。** 用[全长度展开](law.md)的 $Y,R,\alpha=e^2/\sqrt t$。先取任意可微点真空，最后传到单侧真空及其余周期候选。$Y,R$ 均已定义在横向 $L^2$ 上，$R$ 由物质流建立。下面不要求窗口在实空间光滑，代价是统一采用 $\alpha$ 作为误差尺度。

## 结论

对任意固定 $s>0$、$\|h\|_2\le1$ 的实向量窗和充分大 $t$，
$$
       \boxed{\quad
           \mathbb E R(h)^2 e^{s|R(h)|}\le C_s\alpha .
       \quad}                                                       \tag{1}
$$
常数与测试无关。对任意固定有限组 $L^2$ 窗及其所有共同伸缩 $h_L=L^{-3/2}h(\cdot/L)$，有
$$
 \boxed{\begin{aligned}
       \mathbb E e^{Y_L(h)}&=\exp((c(h)-d_{t,L}(h))/2)+o(\alpha),\\
       \mathbb E e^{R_L(h)}&=\exp(d_{t,L}(h)/2)+o(\alpha).
 \end{aligned}}                                                     \tag{2}
$$
$c,d$ 见[全长度首项](law.md#结论)。复线性组合的系数在紧集一致，允许各固定阶导数。也可让窗在 $L^2$ 紧集内变化。本页把上界先做到整个单位球，在传递首项时使用了紧性。

## 格上任意标量包络

取[带孔正分解](../current/patch.md#冻结的标量与可变的键)的 $a=d5^{-h_0}, g=e\sqrt a, t=2Be^2/a, m=\sqrt{2B}g$。固定一个充分大的紧段 $B\in[B_*,5B_*]$，不需要再令 $B_*$ 趋无穷。$\alpha=g^2/m$。取粗格有限支实站表 $F$，令 $w^0=Fe_i$ 是只沿 $i$ 的键表。记 $D$ 为格外差分，$\nabla$ 为普通格差，
$$
        v^0=Dw^0,\qquad \kappa=\|v^0\|^2,\qquad
            O=(X_{h_0},v^0),\qquad
       A_F=\alpha\|\nabla F\|^2+\|\nabla^2F\|^2 .
$$
$X_{h_0}$ 为动能归一真面。先要求 $\|\nabla F\|\le1$，体积在固定 $F$ 后趋于无穷。取原环面边长充分大，$\lambda_0(x)$ 在支撑和周围为 $x_i$，在远处平滑截断，一阶差分一致有界。可取截断离支撑为粗环面边长的固定小比例。按[压平的站表 (2)](../current/mask.md#两个格子)取 $u=D\lambda$，令 $w=F u$。沿 $U\mapsto U e^{i\tau g w}$ 取全部角密度的负对数一阶、二阶导数 $D_w,H_w$，积分了标量和孔的共同相位。将证明
$$
   \mathbb E|H_w-\kappa|+\mathbb E(D_w-O)^2
                                      \le C A_F+o_{\rm vol}(1).    \tag{3}
$$
$o_{\rm vol}(1)$ 对给定的每个 $h_0,N,F$ 在体积趋于无穷时消失。主界常数对其余参数和任意有限支 $F$ 共用，未用 $\|\nabla^2 F\|\ll m\|\nabla F\|$。

由于带孔分解只添加标记和换元，可先在高度 $h_0$ 的整个粗环面上均匀平移分解的原点，连同所有铺分、离散标记的判定及条件定义一起平移，真空原读数不变。后文使用这种平均，使不含测试窗的条件量在格平移下同分布。实际真面和标量的增广律在该高度原本具有这些平移。所有固定原点的稀疏估计及分部积分等式依然成立。

## 常方向的梯度解

在[固定孔相位的条件积分](../convex/phase.md#固定相位的导数)中，$\mathcal I$ 为可变键集。记 $\chi=\mathbf1_{\mathcal I} e_i$，把整个环面的平行方向限制在 $\mathcal I$，不要求它本身是梯度。令 $S$ 为标量条件作用，$\pi$ 为该条件律，
$$
        J_\chi=\sum_b\chi_b\partial_b S,\qquad
        v=\partial_Z\mathcal L^{-1}(J_\chi-\mathbb E_\pi J_\chi).
$$
$\partial_b$ 对实际角求导，$\mathcal L$ 为标量 Neumann 算子，$v$ 在冻结站置零。由[逆平方界](../convex/inverse.md#结论)，对完整正分解有
$$
                        \sup_x\mathbb E|v_x|^2\le C/m .             \tag{4}
$$
说明该引用对整环面的应用。令该环面站数为 $V$，逆测试中的 $D_0,D_1$ 均取整环面，$D$ 取所有可变标量站，故没有截去 $D$ 外解的误差。逐站源界为 $C\ell^3$。在[线性源与三维迹](../convex/trace.md#线性源与三维迹)的 (7)–(9) 取确定方向 $\chi_0=e_i$，$\nabla\chi_0=0$。舍去不可变键的代价是 $o_{\rm pow}(1)V$，由每个固定键不可变的概率和条件标量点界。零标量的线性矩阵 $Q$ 仍满足 $\|QH^{-1/2}\|\le C$，因为只用平坦列和消失、协变差分和曲率块界，未用 $\chi_0$ 的势。这里 $H$ 是零标量的折叠 Hessian。故源 $G=\partial_Z J_\chi$ 有
$$
                  \mathbb E(G,H^{-1}G)\le C V,\qquad
               \mathbb E\|H^{-1}G\|^2\le C V/m .
$$
限制逆的两条迹界在整个可变区也有 $C V,C V/m$，只需环面边长乘 $m$ 大于一。按[逐站截断](../convex/inverse.md#逐站截断的逆测试)测试 $C_Z H^{-1} C_Z v$，切口与块的例外代价都按站求和，至多 $o_{\rm pow}(1)V$。因此该处的 (3) 给 $\mathbb E\|v\|^2\le C V/m$，由上述平移平均得 (4)。这一估计不依赖 $F$。

## 只取角响应的上界

令 $K_\theta$ 为[固定孔角的 Hessian 扣除纯角项](../convex/phase.md#在角方向保留二次系数)，未定义的键行列置零。先证
$$
   \mathbb E\left[
       K_\theta(F\chi,F\chi)-K_\theta(\chi,F^2\chi)
            \right]_+\le C m^{-1}\|\nabla F\|^2 .                   \tag{5}
$$
这里正部在每份条件积分得到的数上取。对称核的二次差总能写成
$-\frac12\sum_{b,b'}(F_{b^-}-F_{b'^-})^2\chi_b\chi_{b'}K_{bb'}$。
以下反复使用
$$
        \sum_x |F_{x+z}-F_x|^2\le |z|_1^2\|\nabla F\|^2 .          \tag{6}
$$
直接二阶导数扣除纯角后的核至多 $C(1+\ell^6)e^{-c d(b,b')}$，故代价在 (5) 内。

对负协方差用[二次差的恒等式 (13)](../convex/trace.md#协方差的二次差)。该式逐份条件积分成立，$F$ 是任意站点乘子，保持每个圆盘的切向条件。第一项 $-\mathfrak t(z_1,z_1)\le0$，直接舍去。余下两项的绝对值之和至多
$$
    \tfrac12\mathbb E_\pi\sum_{x,y}
          (F_x-F_y)^2 |v_x|\,|M_{xy}|\,|v_y|
       +\mathbb E_\pi\sum_x |v_x|\sum_b (F_{b^-}-F_x)^2
                                |\partial_{Z_x}\partial_b S| ,
$$
其中 $M=\partial_Z^2 S$。第一项中 $|M_{xy}|$ 在非对角受确定的指数核加同块的 $Cg^2\ell^6/|Q|$ 支配，后者也可用支在 $|x-y|\le C\ell^4$、幅度 $C g^2\ell^{-6}$ 的确定核，二阶距离矩一致有界。用 (4)、Cauchy–Schwarz 和 (6)，全平均至多 $C m^{-1}\|\nabla F\|^2$。第二项用[混合导数核 (4)](../convex/phase.md#固定相位的导数)及 (4)、(6)，至多 $C\ell^3 m^{-1/2}\|\nabla F\|^2$。故 (5) 成立。若估整个二次差的绝对值，则不能按此法舍去第一项。

把 (5) 中的 $\chi$ 换回 $u$。二次差的矩阵式和[固定相位的距离尾](../convex/phase.md#固定相位的导数)表明，先换为 $\mathbf1_{\mathcal I} D\lambda_0$ 时一端在支撑而另一端在远处，误差为 $o_{\rm vol}(1)$。再用[压平误差 (3)](../current/mask.md#逐点和全空间误差)的逐点版本与 (6)，损失至多 $o_{\rm pow}(1)\|\nabla F\|^2$，因 $g^{-3} e^{-cm d}$ 的二阶距离矩只有多项式损失。这里及下文 $o_{\rm pow}(1)$ 小于 $g$ 任意固定幂。

## 完整密度的二阶导数

在[团相位积分后的 Ward 等式 (13)](../convex/phase.md#共同相位积分后的-ward-等式)中使用 $u=D\lambda$，该梯度在每团内为零，势可因团而异。固定相位的二次差由 (5) 控制，额外的团相位协方差按[相位求和](../current/patch.md#角二次型中的抵消)有
$$
        \mathbb E |u_bu_{b'}C_{bb'}|
             \le C_j g^j e^{-c d_\square(b,b')} \qquad(j>0).
$$
此处只用 $\sup_b\mathbb E |u_b|^4\le C$。盒距离的指数核以格步计二阶距离矩至多 $C n_0^5$，$n_0=5^{h_0}=de^2/g^2$。再用 (6) 得代价 $o_{\rm pow}(1)\|\nabla F\|^2$。

$Du=D(D\lambda_0)=0$，故 $Dw$ 只含 $F$ 的一次差乘 $u$。对每个受影响的面，$|(Dw)_p|$ 的任意固定阶矩范数至多局部的 $C|\nabla F|$ 之和；$(Dw-v^0)_p$ 同一界的常数可换成 $o_{\rm pow}(1)$。由此
$$
     \left\|\|Dw-v^0\|\right\|_{L^2(\mathbb P)}
                       \le o_{\rm pow}(1)\|\nabla F\| .
$$
[角乘子的二阶导](../current/patch.md#两种角乘子)按逐面及逐块的界求和，只付 $o_{\rm pow}(1)\|\nabla F\|^2$。对纯角二次型先用[折叠比较](../convex/response.md#纯角项的局部面界)，再用 $(w^0,H_s w^0)\le\kappa+C\|\nabla^2F\|^2$ 及 $H_s\preceq C D^*D$。合并给
$$
           \mathbb E(H_w-\kappa)_+\le C A_F+o_{\rm vol}(1).
$$
实际角变化有 $q=\partial O=(Dw,v^0)$、$\partial q=0$，$\|q-\kappa\|_2\le o_{\rm pow}(1)\|\nabla F\|^2$。按[两次分部积分 (9)](../current/patch.md#两次分部积分)，
$\mathbb E H_w=\mathbb E D_w^2\ge 2\mathbb E q-\mathbb E O^2$，而 $\mathbb E O^2\le\kappa$ 由真面上界。故负部也有 (3) 所需的界，再展开平方即得 (3)。

## 合成模板上的指数矩

先固定 $t,F$，取体积及细层极限。令 $h_F=a^{-3/2}h_{v^0}(\cdot/a)$ 为[帐篷合成窗](../diagonal/projection.md#两次极限)，因而 $O$ 读为 $Y(h_F)$。置 $c_F=\|P_T h_F\|^2$，由[纯角二阶误差](defect.md#真实方差和粗面模板)，$0\le\kappa-c_F\le C\|\nabla^2 F\|^2$。对实紧段的 $s$，重复[二次分部积分 (5)](law.md#一份长波试验的二次分部积分)，把其中的 $c$ 用 $c_F$。由 (3) 和 $q$ 的估计，
$$
    \left|(\partial_s+s c_F)^2
                      \mathbb E e^{is Y(h_F)}\right|\le C_s A_F .
$$
故由[互补式](law.md#方差的两个读法)
$$
              \mathbb E R(h_F)^2\cosh(sR(h_F))\le C_s A_F .         \tag{7}
$$
这里 $c_F\le1$，没有除以可能很小的 $\kappa$。固定 $\|\nabla F\|\le C_0$ 时只需让 $C_s$ 依赖 $C_0$。固定 $t$ 后，(7) 可按一、二阶格差分的二阶范数逼近，因帐篷合成和所有物质场固定阶矩、复指数均在固定有界测试集内连续。尤其适用于快速衰减格表。

## 分离高频和低频

令 $P=t^{2/3}$，在 $\|h\|\le1$ 的任意实窗上作 Fourier 截断。先以[中心高动量界](ultraviolet.md#结论)及[质量序](spectrum.md#受控参考质量以上的归一化)得
$$
                \mathbb E R(h_{>P})^2\le C/P .
$$
因 $R$ 次高斯，对于 $0<\eta<1$，Hölder 给
$$
  \mathbb E R(h_{>P})^2 e^{s|R(h_{>P})|}
      \le C_{\eta,s}(\mathbb E R(h_{>P})^2)^{1-\eta}
                                  \le C_{\eta,s} P^{-1+\eta}.
$$
取 $\eta<1/4$，右边为 $o(\alpha)$。

低频部分先用支在 $0<|p|\le P$ 的光滑频率环带逼近，写成 $\sum_i\operatorname{curl}(b_i e_i)$，取 $\widehat b=i p\times\widehat h_{\le P}/|p|^2$，纵向可删。每个 $\|\nabla b_i\|\le1$。令 $F_x=a^{1/2}b_i(ax)$。有
$$
 \|\nabla F\|\le C,\qquad
 \|\nabla^2F\|\le CaP,\qquad
          \|h_F-\operatorname{curl}(b_i e_i)\|_2\le CaP .           \tag{8}
$$
头两式用格上 Parseval，$aP\ll1$ 无折回。第三式可逐胞计算。每个帐篷只需格站有限个邻近偏移，平移后系数和为一。面分量 $a^{-3/2}D(Fe_i)$ 是一个格步内一阶导数的平均。对固定胞内偏移和固定的导数积分参数，邻近位置的一阶导数差按格站的平方和乘 $a^3$ 至多 $C(aP)^2$，由带限 Parseval 与位移相位差得。再按偏移和积分参数取平均即证 (8)。$a=2Be^2/t$，所以 $(aP)^2=O(t^{-2/3})=o(\alpha)$。对每个模板用 (7)，差窗用其次高斯参数 $O(aP)$，均给二阶指数矩 $O_s(\alpha)$。有限求和用 $x^2\cosh(sx)$ 的偶凸性及 $e^{s|x|}\le2\cosh(sx)$。频率环带逼近后得 (1)。上述在可微点的证明适用任意充分大 $t$，用相邻粗高度覆盖 $B$ 的固定紧段。单侧真空取极限即可，任意周期候选按[实源夹逼](unique.md#两份单侧律与折点)，$\mathbb E e^{2sR(h)}-1$ 仍是 $O_s(\alpha)$，用 $x^2e^{s|x|}\le C_s(\cosh(2sx)-1)$ 即可。

## 从光滑窗到平方可积窗

给定实 $h\in L^2$，取实 Schwartz 窗 $h'$ 使 $\|h-h'\|\le\delta<1$。对 $\mathcal F_s(x)=x^2(\cosh(sx)-1)$ 用凸性及 (1)，
$$
   \mathbb E\mathcal F_s(R_L(h))
      \le \tfrac12\mathbb E\mathcal F_s(2R_L(h'))
                           + C_s\delta^2\alpha .
$$
第一项由[全长度定理 (2)](law.md#结论)为 $o(\alpha)$，先令 $t$ 大再送 $\delta\downarrow0$。以有限网逼近可对整个紧集一致。方差首项用[全动量的留数公式](../convex/residue.md#结论)及两端真空比较，误差为 $o(\alpha)\|h\|^2$。像[复源扩展](law.md#复源与全部固定阶矩)一样取级数得到 (2)。
