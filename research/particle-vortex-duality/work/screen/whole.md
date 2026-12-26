# 用整格正场排除低次独立点

**条件定理，研究推导待复核。** 三维最近邻自由 XY，取 $\beta_\chi$，假定有一条[非零共形磁子列 M](../radial/template.md)，$1/2<\Delta<1$。只加[整格正场压强检验 (2)](../current/screened.md)，允许不同整数半径选不同非负纵场。则有下列结论。

* 取[小接线严格幂](../../../ising-to-o-n/work/xy-cft/smoothing/pin.md) $\gamma>1/2$。任意内部表示上，预测次数 $p<4\gamma$ 且满足下式 (1) 的点插入为零。这包括次数二。此项不要求非零应力。
* 若另有[磁应力四点](../../../ising-to-o-n/work/xy-cft/stress/diagonal.md) $B>0$，则每个共同聚点上的实际单位格步角流都是维二几何守恒初级，其平移质量谱为精确常密度。这里仍允许几何初级有纯磁空间外的分量。

整格检验已给[标准柱曲率界](../../../ising-to-o-n/work/xy-cft/surface/warm.md)。[先挖内洞的有限环](../radial/pressure.md)能处理任意次数，本页在低次范围内直接使用完整盒。证明不要求整格检验推出有洞检验。

## 一对点与一个固定尺度

记格距 $a\to0$，$Z_a$ 支在 $o(1/a)$ 格步内。以 $m_l(Z_a)$ 表在零场自由 $Q_{4l}$ 中给定 $\partial Q_l$ 后预测的一阶绝对矩，假设每个固定充分小的 $v>0$ 有 $\limsup_a m_{\lfloor v/a\rfloor}(Z_a)\le C_Z v^{-p}$。取一张坐标镜面，$Z,Z'$ 表互为反射共轭的两枚点，设任意互离磁词 $H$ 都满足
$$
            [Z H]=0,\qquad [Z Z' H]=[Z Z'][H].                    \tag{1}
$$
只用这一张镜面，包括空词。要证明 $[Z Z']=0$，其余由[单镜到整壳](../../../ising-to-o-n/work/xy-cft/screen/crossbox.md)即得。

把 $Z$ 放在零点，镜距为 $h>0$。固定 $u>0$ 充分小，$u\le h/1024$，置 $s=\lfloor u/a\rfloor$，$I=Q_s$，$B_s=\partial Q_{8s}$，$C=\partial Q_{10s}$。用 $P$ 表整格自由态，$L$ 是 $Q_{10s}$ 自由图，$q$ 是 $Q_{128s}$ 自由律。下标 $w$ 表在 $Q_{6s}\setminus Q_{2s}$ 加非负纵场。$F_G(I,D\mid w)$ 表在图 $G$ 上同时和分别全钉 $I,D$ 为零角的对数密度比。

按[整格到自由盒的传递](../../../ising-to-o-n/work/xy-cft/winding/pressure.md)，对任意 $\epsilon>0$，可取有限 $U$，使每个充分大的 $s$ 都有 $0\le w\le U/(s^3v_s)$ 满足
$$
       0\le F_L(I,C\mid w)\le F_L(I,B_s\mid w)\le\epsilon,          \tag{2}
$$
其中 $v_s^2=s^{-3}\sum_{Q_s}G_{\beta_\chi}$。第二个不等号只用给定 $B_s$ 后的分隔。内端钉正的条件密度在 $B_s$ 全正时最大，给定更远的 $C$ 全正只取这些条件密度的平均。这个移动外沿的步骤保留了 $B_s$ 外面的完整缓冲带。

取 $O=Q_{64s}\setminus Q_{32s}$。由[逐频率方差估计 (3)](../radial/pressure.md#正场屏蔽无需内部反射偶性)，任意分别读 $I,O$ 的有界函数满足
$$
     |\operatorname{Cov}_{q_w}(f,g)|
             \le C_0\|f\|_\infty\|g\|_\infty
                          \sqrt{e^{2\epsilon}-1}.                  \tag{3}
$$
该估计按 $C$ 切成 $L$ 和外图即可。内部有无洞不进入证明，外图的固定比例上盖仍成立。常数与 $U,w$ 无关。

## 把内端截到有界

令 $l=\lfloor s/8\rfloor$，取充分大而固定的整数 $b$，$r=\lfloor l/b\rfloor$。以 $p_l$ 表零场自由 $Q_{4l}$ 在 $\partial Q_l$ 上的边缘，以 $v p_l$ 表同图删去穿过 $Q_{8r}$ 的边后的边缘。令 $f$ 为 $Z_a$ 在 $\partial Q_l$ 的内核预测。按[两道切口](../../../ising-to-o-n/work/xy-cft/stress/trim.md#只保留原先两个固定模板检验)及[平方亲和度的事件界 (2)](../../../ising-to-o-n/work/xy-cft/risk/affinity.md)，有
$$
      |f|\le K m_r(Z_a) v,\qquad
      \int_E v\,dp_l\le K p_l(E)+K b^{-4\gamma}.
$$
第一式在 $4r,8r$ 切出两道，第二式把 $Q_{8r}$ 内的图视作外挂。两式的 $K$ 与 $b$ 无关。取 $E=\{v>2K\}$，即得 $\int_E v\,dp_l\le 2K b^{-4\gamma}$。在 $2K^2m_r(Z_a)$ 处按模截断 $f$ 得 $f_b$。

由于 $w$ 离 $Q_{4l}$ 有空隙，$q_w$ 的 $\partial Q_l$ 边缘不超过 $K' p_l$。确实从零场自由盒向外补边和加正场时，边缘密度比在所读壳全正时最大，再用四倍盒外沿全正上盖，见[正项与钉扎密度](../thermal/increment.md#先加正项)。故
$$
   \limsup_a\|f_b\|_\infty\le C_{Z,u} b^p,\qquad
   \limsup_a E_{q_w}|f-f_b|\le C_{Z,u} b^{p-4\gamma}.               \tag{4}
$$
尺度取整可在更小固定比例的半径先作预测再切四倍盒，常数至多改一固定倍。特别地，(4) 在 $U$ 任意大时仍有同一常数。直接把原格 $Z_a$ 的上确界代入 (3) 不会给出这个结论。

## 外端换权和变动的磁窗

令
$$
          \rho=\frac{dP_O}{dq_O},\qquad
          g=\frac{dE_P[Z'_a;\,O\in\cdot]}{dq_O}.
$$
两者一致有界。对第二个读数，先在 $Z'_a$ 的一个小固定比例壳做预测，再切它的四倍盒和 $Q_{128s}$ 外沿。两份记录距切口都有固定比例间隙，删边比较后只付 $Z'_a$ 的一份预测矩。写 $W=\sum w_i\cos\theta_i$，$D_w=E_P e^W/E_q e^W\ge1$，下界由 Ginibre 补边。因 $O$ 分隔全部内读数与 $Z'_a$，有
$$
 \begin{aligned}
    E_{q_w}\rho &=D_w,\\
    E_{q_w}[f\rho]&=D_w E_{P_w} Z_a,\\
    E_{q_w}[fg]&=D_w E_{P_w}[Z_a Z'_a].
 \end{aligned}                                                     \tag{5}
$$
特别 $D_w$ 也有一致上界。

每个固定 $U$ 下，(1) 给出
$$
          E_{P_w} Z_a=o(1),\qquad E_{P_w}[Z_a Z'_a]=[ZZ']+o(1)      \tag{6}
$$
对上述全部 $w$ 一致。为说明这一点，先把 $e^W$ 展成固定阶幂。在共同归一 $z(a)$ 下，$z(a)v_s$ 有正有限极限，由 M 的二点盒和可知。故每枚归一磁腿的离散权不超过 $C_{U,u}a^3$，总变差有界。在互离紧集上用 (1) 及核的一致收敛，直接对差求和，不必让 $w$ 本身趋向一个窗。碰撞窄带在两端先做零场预测并切出小盒，按[带端权的磁矩传递](../../../ising-to-o-n/work/xy-cft/stress/vacuum.md#只用分离点的版本)用同色 Wick 及 M 的二点无对角质量删带。对指数尾也先切两端，以外图上固定 $U$ 的次高斯矩控制。这里无需让 $U$ 与格距同时趋于无穷。

将 (3) 用于 $f_b$ 与 $\rho,g$，用 (4) 换回 $f$。由 (5)–(6) 先控 $E_{q_w}f$，再控 $E_{q_w}[fg]$，得
$$
          |[ZZ']|\le C_{Z,u}\left(
           b^p\sqrt{e^{2\epsilon}-1}+b^{p-4\gamma}\right).
$$
先令 $\epsilon\downarrow0$，再令 $b\to\infty$，即证断言。

## 原键流

另有 $B>0$ 时，[同列应力通量分解](../radial/extension.md)把原键流写成 $j=J+R$，其中 $J=\tfrac12 Dj$，$R$ 预测次数至多二。按[零能量分组](../radial/pressure.md#两组互离词)，$R$ 的每个分量满足 (1)。故 $R=0$，$j$ 本身是非零的维二几何极向量初级。其平移质量谱为 $\pi C_*\,dM$，$C_*$ 是实际流二点系数。证明只去掉了零能量项，未令 $C_*$ 与纯磁投影的平方范数相等。
