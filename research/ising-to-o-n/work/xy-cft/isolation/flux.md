# 四面体上的一个尺度积分

**条件推导，待复核。** 继续[两图移动](transit.md)。下文把共形场割线估计中尚未处理的项写成一个局部四形式的积分。这里没有假设它消失。它比逐阶构造[局部原函数](../exit/form.md)的要求窄，只看第二张平坦图中特定一簇的尺度及平移配对。

## 配对及费用

沿用[双侧比较](../exit/assemble.md)的 $P,Q,\delta_Q,\epsilon,D,k,m,F,\omega$。只采用该文的第一项预测前提。取[扩大的插值余项](../exit/far.md) $R_F$，按 $P$ 的磁窗建立，取 $\eta>0$ 如[终面估计](terminal.md)。令 $\mathcal A=m^B\omega^{1-\theta}$，$\theta>0$ 可任意小，$B$ 固定，与 $\theta$ 无关。粗表测试取该文最后一节的近最大值 Hellinger 检验，或任意固定的复指数窗。下文 $R=p,q$ 分别表示在 $P,Q$ 中作真实配对。单个倍率 $\lambda$ 中，当 $R=q$ 时对 $R_F$ 中每个磁信号另乘 $(\lambda\epsilon)^{\Delta_Q-\Delta_P}$，所得记为 $R_F^q$，$R_F^p=R_F$。这不改变报告表，表始终按各自的磁维数给定。记 $\mathbb E_*$ 为[外部相似变换](transit.md#两个方向的移动)的有号平均及第一图的格移与剖分相位平均。

若 $V$ 是球面表上的随机量，写
$$
                [V]_R=\operatorname{Cov}_R(V,R_F^R).
$$
存在固定的 $\nu>0$，使得
$$
  \delta_Q R_F=
        \mathbb E_*\sum_{R=p,q}[A_R(Y(0,0))]_R+
                O_\theta(D\epsilon^\nu\mathcal A).                  \tag{1}
$$
确实对每个 $\lambda$，先按[共同噪声公式 (2)](../exit/joint.md)把粗测试的解码换成真读数，两个未共享的报告噪声各自在 $Y$ 中保留。大平移 $\lambda L z_0$ 对解码只平移第一图均匀区的中心，取密度支撑充分小则全体粗读数仍在内区。一次共享噪声系数乘 $N_P(R_F)=0$。用[两份真律](../exit/factor.md)时左侧的 $1-\mathbb E_q\ell^2$ 换一，费用 $O(D^2\epsilon^{-25}\mathcal A)$。再用[撤回单位](../exit/assemble.md#撤回单位与真实割线)，因每个倍率固定且 $(\Delta_Q-\Delta_P)\log(\lambda\epsilon)=O(D|\log D|)$，可取 $\nu\le\min(\eta/4,2K/(a+4))$。不必把第二份真律在右侧的配对换成第一份。近最大值测试需要的 $\omega\le CD\epsilon^{-12}$ 只用整表 Hellinger 界及再生。

局部 $\omega_I$ 的各系数连同一次导数在 $R$ 下都有
$$
  \|\cdot\|_{p_1}\le C D\epsilon^{-\zeta},
       \qquad p_1>2,\qquad 0<\zeta\ll\eta .
$$
这是[短盒导数](../exit/assemble.md#定位混合形式)和同一高阶插值，$p_1$ 可随 $K,\zeta$ 调整，$h$ 的固定幂可在最后通过选 $\kappa$ 吸收。$R=q$ 时若一项的局部信号支在半径 $\epsilon^{1/2}$ 的球内，或全在 $B_{\epsilon^{-1/4}}$ 外，或满足[大窗条件](../exit/wide.md#局部异常事件)且宽度至少 $\epsilon^{-1}$，则其乘速度后的配对直接为
$$
                   O_\theta(\epsilon^{-C}D^{1.1}\mathcal A).         \tag{2}
$$
实际用的是[含一根的小量 (3)](../exit/factor.md#只需一根满足局部事件界)在该短盒上的版本。也可将 $f_q(l)=l^2$ 的导数按 Leibniz 展开，每项含两枚在二阶有 $D^{0.99}$ 的因子，按该文的 $D^{1/5}$ 分割和局部事件界即可。常数 $C$ 包括速度上界，随 $C_U$ 增加，可在 $K$ 前固定。对全表本身 $A_q=\ell^2$ 若它的全部信号都在同一外区也如此，此时用整表二阶界 $H_*\le C D\epsilon^{-12}$。全程不以 $L^2$ 范数的二次小量代替 (2)。

[移动公式 (2)](transit.md#外微分与单纯形边界)中的 $\mathcal E$ 由略高于二阶的[梯度误差 (3)](../exit/ring.md)及速度界，配对至多 $C_\theta\epsilon^{-C}D^{3/2}\mathcal A$，包括中间面的全部计数。以下均取 $K$ 足够大，使带 $D^{1.1}$ 或更好幂次的项可收入 (1) 的余量。

## 没有经过极点的部分

先看 $P$ 中的项。凡信号全在 $B_{cL}$ 外，直接由测试的高谱截止 $b$ 得到
$$
                       |[V]_p|\le C\|V\|_2\mathcal A L^{-b}.         \tag{3}
$$
这里 $m$ 的固定幂吸收到 $\mathcal A$ 中。在起初选 $C_U$ 后再增大 $b$，全部这些项连同敷设格数及 $\epsilon^{-C}$ 的速度费用均可略去。$Q$ 中对应项用 (2)。

* $A_R(Y(1,0))$ 全在远区。第二图从 $|y|\ge c_*$ 开始，变换后窗距原点至少 $cW$；第一图同样在外，由 (1) 中的反演可见。外部倍率有固定正下界。
* 在 $T_k$ 上，未加 $G$ 时一枚局部形式的球面直径至多 $\epsilon^{-C_0}s_U$，$s_U=e^{-U}$。如不遇物理球 $B_{\epsilon^{-2}}$ 即属远区。如相遇，取 $C_U$ 充分大，整枚插入可放进宽 $r=\epsilon^{-C_1}s_U$ 的欧氏球。$C_0,C_1$ 为绝对固定数，因该物理球离球面无穷点至少 $c\epsilon$，逆投影在半个此间距内只损失固定幂。将速度乘积也视作普通内端，平均独立报告噪声及中心化。由[三次速度损失](transit.md#速度的三次损失)，这些内端某个略高于二阶的范数之和至多 $C D\epsilon^{-C_2}s_U^{-3}$，$C_2$ 仍独立于 $C_U$。每个内端在作 $\lambda,z_0,O$ 的平均时，仅整体施以相似变换。因此[终面 (3)](terminal.md#同一个伸缩多项式)对任意中心给
$$
       C_\theta D\mathcal A\epsilon^{-C_2}s_U^{-3}L^{-3}
                                      (r^{3+\eta}+L^{-J-1}).
$$
先取 $C_U$ 使 $\eta C_U>C_2+(3+\eta)C_1+10$，再取 $J>3C_U+C_2+10$，$b\ge J+5$，即可。$Q$ 仍用 (2)。
* 在 $B_k(0)$ 上，第一图平坦中心区以外全在远区。中心区每个元组及其所读标签在同一格距半径 $C h$ 内，以第一图仿射收缩，物理半径变成 $C h\epsilon s$，$s=e^{-u}$。固定单纯形参数后，$du$ 速度只付 $h$ 的固定幂，每个单纯形方向多付 $s^{-1}$。全部规则按格长 $h$ 周期平移。先按确定的中心规则补到无穷整格，尾用 (3) 中的 $L^{-b}$ 改为距原点的负 $b$ 次幂求和；外部平移支撑足够小，确保全部所扣尾在远区。按单位格移与模 $h$ 的剖分相位作平均，得到以 $(\lambda\epsilon h)^{-3}$ 为密度的中心积分。收缩中心与胞心的固定偏差只平移积分。空间转动平均后，[无权局部积分](../exit/broad.md#插值与结论)使总费用至多
$$
  C_\theta D\mathcal A\epsilon^{-\zeta} h^C\epsilon^{-3}
                \int_0^1 s^{-3}(\epsilon h s)^{3+\eta}\,\frac{ds}{s}
      \le C_\theta' D\mathcal A\epsilon^{\eta/2}.
$$
这里 $k-1\le3$ 是必要的。$Q$ 只在实际表上用 (2)，无需补出无穷整格。

最后考察 $B_k(1)$。第二图平坦中心区外仍只遇远区。在中心区，作用为
$$
              y\longmapsto W O_0\big((1-s)v+sy\big)
$$
再作 $G$。除距 $y=0$ 至多 $Ch$ 的常数多个单纯形外，全部局部支持都离零至少 $cWh$，适用 (3)。取 $0<\beta<1/100$ 充分小。对余下单纯形在 $s\ge\epsilon^\beta$ 的段，格宽至少 $cW\epsilon^\beta$，归一速度总费用至多 $C h^C s^{-3}$。用[大窗估计 (1)](../exit/wide.md)给 $P$ 一次固定幂增益，再取 $\beta,\zeta,\kappa$ 足够小，胜过速度和局部小量的固定损失。$Q$ 此段也满足 (2)。在 $s<\epsilon^\beta$ 的段，距零至少 $ch$ 的单纯形仍只能遇到远区，因 $|y-v|\le C h$。由极点的选取，剩下的仅为 $I_*$。

## 只余一个四面体

定向 $I_*$ 使其在 $y$ 坐标中为正，记对应四面体为 $\mathcal D$。把 $I_*$ 中用到的短盒放在第二图的原格坐标。$Y_{\tau,\xi}$ 表把这些信号的窗作 $y\mapsto e^\tau y+\xi$ 后的真实报告，所用高斯噪声固定。定义
$$
   H_R=\mathbb E_Z\!\left[(Y_{\tau,\xi}^*\omega_{I_*})
               (\partial_\tau,\partial_{\xi_1},
                   \partial_{\xi_2},\partial_{\xi_3})\big|_{0,0}\right].
$$
这是支在 $B_{Ch}$ 的单个内部不变普通读数。以 $(H_R)_{w,x}^{O'}$ 表其所有真窗及速度窗施以 $y\mapsto x+wO'y$ 的同一归一相似变换，$O'=OO_0$。令
$$
 \begin{aligned}
    \mathcal D_s^G&=\lambda(L z_0+W(1-s)O'\mathcal D),\\
    \mathfrak B_R(G)&=\int_{s_U}^{\epsilon^\beta}
       \frac{ds}{s}\,(\lambda W s)^{-3}
         \int_{\mathcal D_s^G}[(H_R)_{\lambda W s,x}^{O'}]_R\,dx .
 \end{aligned}
$$
则以上估计给出
$$
  \boxed{\quad
     \delta_Q R_F=-\mathbb E_*\big(\mathfrak B_p(G)+\mathfrak B_q(G)\big)
                      +O_\theta(D\epsilon^{\nu'}\mathcal A),
          \qquad \nu'>0 .
        \quad}                                                     \tag{4}
$$
确实在第二图先变换 $v$ 为 $x=\lambda(L z_0+W(1-s)O'v)$，用绝对值雅可比。拉回四形式的三个 $v$ 方向各为 $(1-s)/s$ 倍平移。$u$ 方向是负的对数伸缩加一项平移，后者在外积中为零。体积因子合成 $(\lambda W s)^{-3}$，负号来自负的对数伸缩。此式不要求 $\mathcal D$ 在反射下对称，亦未在积分中对 $Q$ 的高能投影作未经消元的延拓。

对 $p$ 侧可把内积分扩到 $\mathbb R^3$，因为漏出部分的所有支撑在 $cWh$ 外，而且有 (3) 的位置衰减。于是可把 $O'$ 的平均收到 $H_p$ 内。若后续证明一种带统一幂的原函数估计，只需对这一枚四形式，且只需在这个配对中使用。对 $q$ 侧没有从总质量 $O(D^2)$ 推断同尺度最优测试也多出一幂。若 (4) 右侧积分同样为 $O_\theta(D\epsilon^{\nu''}\mathcal A)$，$\nu''>0$ 与 $\theta$ 无关，按[有限表吸收](../exit/assemble.md#撤回单位与真实割线)即得到真实割线的维三响应和幂次余量。预测前提、极点积分的小量和[维三核条件](countable.md)均尚未在临界 XY 建立。
