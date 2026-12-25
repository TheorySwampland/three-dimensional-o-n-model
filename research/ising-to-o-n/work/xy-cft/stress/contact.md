# 一个活动应力与固定应力点的接触延拓

**条件定理，研究推导待复核。** 沿用[任意多应力分离核](seam.md)的共形磁场、真场分隔、宽隙偶转移紧性及 $B>0$。这些前提可一并由[同一帽窗的条件](laplace.md)取得。取
$$
          H=\prod_j T(A_j,z_j)\prod_l\Phi(f_l),
$$
其中 $z_j$ 互离且与光滑紧支磁窗 $f_l$ 的支撑互离，磁窗间允许重叠。令
$$
 E(v)=\tfrac12(\nabla v+(\nabla v)^t)-\tfrac13(\operatorname{div}v)I
$$
为速度的无迹对称梯度。将[各点共形速度的变分公式](seam.md#其余应力点也可作局部共形运动)用作任意光滑速度的接触约定，即
$$
 \begin{aligned}
   D_v\Phi(f)&=\Phi(-\operatorname{div}(vf)+(\Delta/3)(\operatorname{div}v)f),\\
   D_v T(A,z)&=(v(z)\cdot\partial_z+\operatorname{div}v(z))T(A,z)
                 +T([R(z),A],z),\qquad R=\tfrac12(\nabla v-(\nabla v)^t).
 \end{aligned}
$$
这里 $(\nabla v)_{ij}=\partial_jv_i$。对 $H$ 按乘积法则，未另加剪切作用项。

那么存在一个显式分布 $\mathcal T_H$，在 $\mathbb R^3\setminus\{z_j\}$ 等于含磁窗接触的 $\langle T(x)H\rangle$，对**一切**光滑紧支速度满足
$$
         \boxed{\qquad \mathcal T_H(E(v))=\langle D_v H\rangle .\qquad}   \tag{1}
$$
本页固定一个活动插入。远离其余测量的一对碰撞有[交换对称性](swap.md)，尚未使多个固定点同时合并。该延拓包含局部减项，未把它等同于两个裸格点模板在碰撞处的极限。

## 真空项与球对称主值

在固定 $z_j$ 附近，写 $H=T(A_j,z_j)H_j$，$x=z_j+r n$，$|n|=1$。对任一对称无迹矩阵 $A$，有
$$
 \langle T(A,x)H\rangle
  =r^{-6} C_T \big(A:I_n A_j I_n\big)\langle H_j\rangle
          + O_H(|A|r^{-6+2\Delta}),\qquad I_n=I-2nn^t .               \tag{2}
$$
第一项关于 $n$ 反号为偶。为证余项界，在 $x,z_j$ 分别取半径 $r/8$ 的球。把每个 $r^3 T$ 换成该球的接缝读数，由[接缝各阶范数](seam.md#逐球代入)，二者相乘的二阶范数一致有界。乘积是内部反号偶，且支于 $B(z_j,2r)$。它的期望由标准应力二点核给出。中心化后向与其余固定插入相隔的固定小球外预测，多得 $O(r^{2\Delta})$，由[径向偶层下界](fusion.md#只假定共形子列时)及[接缝等距](../../ising-iii/germ.md#正交投影与径向-hilbert-空间)。其余应力用固定球的接缝读数，磁窗是普通变量，乘积二阶范数有界。故 (2) 对方向一致。

记 $K_H$ 为避开所有 $z_j$ 的活动应力分布，包括已有的磁窗接触。当光滑紧支对称无迹测试 $a$ 在各 $z_j$ 处至二阶的 Taylor 多项式为零时，定义
$$
 K_H^{\rm pv}(a)=\lim_{\epsilon\downarrow0}
    K_H\left(a\prod_j\left(1-\chi\left(\frac{\cdot-z_j}{\epsilon}\right)\right)\right),            \tag{3}
$$
$\chi$ 为球对称光滑紧支、近零等于一的截断。这一极限存在且与所选球对称截断无关。事实上 $a$ 的三次齐次项为奇，与 (2) 首项逐球面积分为零。四阶余项乘首项及三次项乘误差均局部可积。不同点的截断可独立送零。

## 应变的二阶 Taylor 多项式

任意给定对称无迹的二次以下矩阵多项式 $a_*$，都存在三次以下向量多项式 $u_*$ 使 $E(u_*)=a_*$。证明只用三维。若 $E(u_*)=0$，写 $s=\operatorname{div}u_*/3$，则
$$
 \partial_i\partial_j u_{*,k}
      =\delta_{ik}\partial_j s+\delta_{jk}\partial_i s
                                      -\delta_{ij}\partial_k s .
$$
对 $k$ 求散度得 $\partial_i\partial_j s=-\delta_{ij}\nabla^2s$，取迹即知 $s$ 为仿射函数。故核只有平移三维、转动三维、伸缩一维及特殊共形三维，合计十维。向量多项式空间维数 $3\binom{6}{3}=60$，目标空间维数 $5\binom{5}{3}=50$，由秩即得满射。可在每个齐次次数上固定一个线性右逆。

于是给任意 $a$ 可在各 $z_j$ 周围取对应的三次多项式，再于互离小球中截断拼接为光滑紧支速度 $u$，使 $a-E(u)$ 满足 (3) 的消失条件。定义
$$
        \mathcal T_H(a)=K_H^{\rm pv}(a-E(u))+\langle D_u H\rangle .        \tag{4}
$$
按上述固定线性选择，(2)、(3) 给出连续性。任意矩阵测试先取其对称无迹部分，故结果对称无迹。

## 选择无关与 Ward 等式

只须证明若 $E(w)$ 在各 $z_j$ 的二阶 Taylor 多项式为零，则
$$
                   K_H^{\rm pv}(E(w))=\langle D_w H\rangle .             \tag{5}
$$
此时 $w$ 在各点的三次 Taylor 多项式都是共形 Killing 速度。截断、相加后得到速度 $w_0$，在各点邻域等于相应的共形速度。[局部共形 Ward 等式](seam.md#其余应力点也可作局部共形运动)已给出 (5) 对 $w_0$ 的情形。

故可设 $w$ 在各点的三阶及以下导数全为零。以 $\eta_\epsilon$ 表示 (3) 中的截断乘积。$\eta_\epsilon w$ 在各点旁恒为零，故可用同一 Ward 等式，右边等于 $\langle D_w H\rangle$，因为截断不碰磁窗，且 $w,\nabla w$ 在各点为零。左边除 $K_H(\eta_\epsilon E(w))$ 外，只多出
$$
      K_H\big((w\otimes\nabla\eta_\epsilon)^{\rm sym,0}\big).
$$
在第 $j$ 个截断环上，$w$ 的四次齐次项为偶，$\nabla\eta_\epsilon$ 为奇，故与 (2) 首项积分为零。余下费用为 $O(\epsilon+\epsilon^{2\Delta})$，因环体积为 $O(\epsilon^3)$、梯度为 $O(\epsilon^{-1})$。取极限即得 (5)。

对两个选择取差，(5) 给出 (4) 与速度选择无关。无碰撞测试可取 $u=0$。对 $a=E(v)$ 可直接取 $u=v$，故有 (1)。这也证明在指定作用 $D_v$ 且要求对二阶 Taylor 多项式消失的测试取 (3) 时延拓唯一。特别地，相似变换无需保留某个特定多项式右逆。若不指定 (3)，这里没有排除三阶接触导数的自由度。

## 从分离模板读取

(4) 中可始终用支在固定应力点邻域内、避开全部磁窗的多项式截断。第二项于是只含已有的分离位置导数以及应力、磁窗的配对。第一项在任意固定 $\epsilon$ 处避开其他应力点，由[逐球代入及磁窗接触估计](seam.md)取得。每一步均可先取固定模板宽度并用[格点磁核及磁窗删带](diagonal.md#原格点实现)，再缩宽，最后送 $\epsilon$ 到零。故这是一项从原格点读数出发、带指定减项的迭代极限。以上没有给出固定格步半径，也没有将 $\epsilon$ 直接设为格距。
