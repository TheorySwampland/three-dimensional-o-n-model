# 用实际点矩重新对齐移动磁参照

**原格研究推导，待复核。** 取[反例窗](../activation/envelope.md)内部的一段，$d\downarrow0,\ L=\log(\mathrm e/d),\ \rho=2\gamma$。对任一预先给定的固定倍数 $L$ 可共用同一个正驻定参照 $p_z$，其中 $z$ 在实零层，$z\to0$。按[移动高阶估计](../extended/model.md#结论)的记号，$q_i$ 是第 $i$ 层实际字母律，$y_i=(q_i-p_z)\mathbf F$。设所需的稍大窗口中
$$
  d_{\rho,4}(q_i,p_z)\le d^{1-o(1)},\qquad
         |y_i|\le d^{1-o(1)},\qquad
                  H_\nu(t_i)+\sigma(t_i)\le C d^{\mu},\quad \mu>0 .
$$
特别可用[慢速窗口](../activation/slow.md)中任一内部时刻自己的共同参照。取任意预定充分高的次数 $N>\rho+2$，以下 $\mathcal M_z$ 为 [Ca3](kernel.md) 的点矩图，$R=R_z$ 为[移动磁柱一步](../extended/homolog.md#归一到固定柱)。选取 [Ca4](whitney.md#基点的一次项) 中首导数可逆的固定一组磁矩，$Z_i$ 指同一组[原格读数](actual.md#结论)，按单位距的真实磁首层读取。

## 点矩坐标

有唯一的趋零实际列 $y_i^\#$ 满足
$$
    \boxed{\qquad
           \mathcal M_z^{[N]}(y_i^\#)=Z_i,\qquad
               |y_i^\#-y_i|\le C_\epsilon d^{\rho-\epsilon}.
          \qquad}                                                  \tag{1}
$$
$\epsilon>0$ 可任意预定。此界不要求 $d^{-\epsilon}$ 小于任一对数，且没有把 (1) 第二项当成 $o(a^2)$。所有图上的截断可先按要求提高。$\mathcal M_z^{[N]}$ 视为普通多项式，(1) 首式为实数等式。

先由 [Ca4 (1)](whitney.md#结论) 得其导数在共同小球中接近可逆矩阵，零次趋于基点值。于是各处的实际逆存在且在共同小球 Lipschitz。以下对任意固定层 $i$ 比较，估计在所需的所有层同时成立，常数不依赖 $i$。

## 先用另一段较短的距离

给定 $\epsilon$，预先缩小[移动图近似 (2)](../extended/model.md#结论)的幂损失到 $\epsilon/10$。取
$$
           k'=\lfloor\alpha'\log_b(1/d)\rfloor ,
$$
其中 $\alpha'>0$ 稍后固定充分小。以第 $i-k'$ 层为起点，对 $j=k'+O(1)$ 的上述标记矩，真实律 $q_{i-k'}$ 和形式 $\mathcal Q_z(y_{i-k'})$ 的原始分子及分母二点相差至多
$$
                      C d^{\rho-\epsilon/10} b^{C_Nj}.
$$
在 $p_z$ 的二点零次有共同下盖 $c b^{-Cj}$，形式至 $N$ 次的各系数有 $C b^{C_Nj}$ 共同上界。当 $\alpha'$ 充分小，按普通 Taylor 比较负幂，未保留的项在 $y_{i-k'}$ 至多 $C d^{N+1-o(1)} b^{C'_N j}$，上述误差改用 $C'_N$ 后仍可使用。先固定 $\alpha'$ 使 $C'_N\alpha'<\epsilon/10$。这里的指数只用柱泛函半宽上界、二点下盖及固定次数，不依赖 [Ca5](actual.md) 随后要取的消去次数。用该文 (1) 取精度 $A>\rho+2$，同一多项式施于两边，得
$$
             Z_i=[\mathcal M_z\circ R^{k'}]_{\le N}(y_{i-k'})
                                     +O(d^{\rho-\epsilon/3}).
$$
其中 $j-k'$ 的有限范围在 $\alpha'$ 以后固定，只改常数。

对任一 $|j|\le C L$，实际柱步 $y_{j+1}=R(y_j)+O(d^{\rho-\epsilon/10})$，而 $D R=1+o(1)$ 在所用的小段上。有限次截断的 $R^{\pm k}$ 各系数至多 $d^{-o(1)}$，由[代入矩阵](jet.md#结论)的幂估计。在 $O(L)$ 步上，实多项式的常规迭代与逐步截断的差至多 $d^{N+1-o(1)}$，逐步截断保持输入 $d^{1-o(1)}$，每次舍去的量再乘 $d^{-o(1)}$ 即够。故右边可换成 $\mathcal M_z^{[N]}(y_i)$ 加 $O(d^{\rho-\epsilon/2})$。用局部逆得 (1)。

## 对任意主尺度的匹配

另取给定充分小的固定 $\alpha>0$，$b^k\asymp d^{-\alpha}$，从 $i-k$ 开始读这批标记。用 $y^-=[R^{-k}]_{\le N}(y_i^\#)$，有
$$
       |y^- - y_{i-k}|\le C_\epsilon d^{\rho-\epsilon}.
$$
因此可在[局部剩余权](../closure/residue.md#结论)中采用这个参数。取 [Ca5](actual.md#结论) 的多项式，记
$$
          D_j=C_j(q_{i-k},X)-C_j\big(\mathcal Q_z^{[N]}(y^-),X\big),
$$
第二个比值可按原分子、分母先代入实数 $y^-$ 再作普通除法。若 $N$ 预取充分大，$\alpha$ 在 $N$ 以后取充分小，则对任意预定固定整数 $n$ 有
$$
 \boxed{\quad
          \left.\Pi(E)D_j\right|_{j=k+n}
                 = Z_{i+n}-
                     \mathcal M_z^{[N]}
                         \left([R^n]_{\le N}(y_i^\#)\right)
                                     +O(d^{\rho+1}) .
             \quad}                                                \tag{2}
$$
特别 $n=0$ 时右边只留误差。确实实比值与正式比值之差仍用辅助段的 $d^{N+1-o(1)}b^{C_N' j}$，要求该项小于 $d^{\rho+1}$ 不限制随后点谱截止。再用形式上正逆移位复合及截断估计即可。$\alpha$ 和用于证明 (1) 的 $\alpha'$ 没有大小约束。

## 同一时刻的速度差

以 $V_i$ 为[实际完整三次速度](../extended/transverse.md#有限表中的全纯函数)，$\mathcal J=J_0^x$ 为[基点三次到磁检测柱的一次响应](../extended/homolog.md#归一到固定柱)，$B=D_y\mathcal M_0(0)$，$w_i$ 为完整包络。令 $p_i^\#=\mathcal F_z^{[N]}(y_i^\#)$。在 (2) 取 $n$ 任何固定整数，有
$$
   \left.\Pi(E)D_j\right|_{j=k+n}
     = n B\{\ell\,\mathcal J P_{\rm m}V_i-p_i^\#\}
                       +o_n(w_i+|p_i^\#|)+O(d^{\rho+1}).            \tag{3}
$$
确实在实际轴上，[有界时间的物理点矩式](../extended/series.md#结论)及[基点的微分](../extended/base.md#公式)给 $Z_{i+n}-Z_i=n\ell B\mathcal J P_{\rm m}V_i+o_n(w_i)$。唯一的非磁插入在基点为零，第一磁层的定标就是单位距二点。另一端 $\mathcal F_z(0)=0,\ D_y\mathcal F_z=o(1)$，故固定步的层间增量为 $n p_i^\#+o_n(|p_i^\#|)$ 加有限截断误差。用 (1) 的匹配及 $D_y\mathcal M_z\to B$ 得 (3)。这里只对已配准的柱位置求 $\mathcal F_z$，不用 $\mathcal F_z(y_i^\#)-\mathcal F_z(y_i)=o(d^\rho)$。
