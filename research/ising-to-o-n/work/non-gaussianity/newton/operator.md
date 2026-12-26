# 真桥时钟上的余图磁核与二荷核

**研究推导，待复核。** 在[任意荷末图算子](../stair/terminal.md)中保留第二次幂，在同一份角表上向一次与四次插值。结合[逐边和逐处高荷界](../returnpath/pair.md#结论)，得到以下加强，允许看完路径再选择固定数目时段。

## 结论

三维零场最近邻铁磁单位球面，固定有限 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)取周期热力学极限。沿用[原末图估计 (1)](../stair/terminal.md#结论)的 $T^I,q,S,D,d,k$，即 $T^I$ 是一条普通桥在固定数目以内的时间区间并 $I$ 上的实际时间，$q=\mathbf1-T^I$，$S=T^I$ 或 $-\log q$，$D\subset Q_{CR}$ 为边长 $d$ 的格盒或单格厚坐标面片，$k=3,2$。端点取 $Q_{CR}$ 中的点，切口在端点或该大盒内。记
$$
 a_h=X_h/h^3,\qquad B_h=\max_{1\le l\le h}(l/h)^3b_l,\qquad
      \mathcal U_{k,n}(d)=1+\max_{1\le h\le d}
              h^k B_h\left(\frac{B_h}{\sqrt{a_h}}\right)^{4n/3}.
$$
这里 $X_h$ 是普通盒和，$b_h$ 是轴向二荷二点的平方根。取正整数 $n$，在 $q$ 上按实际半径计算
$$
 K_{n,q}(i,j)=\langle z_i^n\bar z_j^n\rangle_q,\qquad
 D_{n,q}(i,j)=K_{n,q}(i,j)/(q_iq_j)^n\quad(i\ne j),\quad
 D_{n,q}(i,i)=1 .
$$
对每个 $\epsilon,M>0$，除去热力学上极限为 $O_{\epsilon,M}(R^{-M})$ 的未归一桥质量，同时对以上全部时段、盒和 $P=K_{n,q},D_{n,q}$ 有
$$
 \boxed{\qquad
       \|\sqrt{S|_D}\,P\sqrt{S|_D}\|_{\rm op}
            \lesssim_{\epsilon,M,n} R^\epsilon \mathcal U_{k,n}(d).
       \qquad}                                                       \tag{1}
$$
设 $p=\limsup\log_R(R^3b_R)$、$\beta=3-p$。一般有 $\mathcal U_{k,n}(d)\lesssim_\epsilon R^\epsilon d^{(k-(1+2n/3)\beta)_+}$，因为 $B_h\lesssim a_h\lesssim h^{-1}$、$B_h\lesssim_\epsilon h^{-\beta+\epsilon}$。若 $x=2$，沿[磁上指数二](charge.md#结论)的尺度列 $X_R\lesssim R^3g_R$、$X_R=R^{2-o(1)}$，则 $a_h\gtrsim_\epsilon R^{-\epsilon}/h$，故次数幂进一步改成
$$
      \gamma_k(n)=\left(k-\beta-\frac{4n}3(\beta-1/2)\right)_+ .
                                                                    \tag{2}
$$
特别沿此列，若 $p\le3/2$，普通磁核在三维盒上至多付 $d^{1/6}$，单张面片上没有 $d$ 的正幂。若 $p\le10/7$，三维盒的普通磁核也没有 $d$ 的正幂。所有这些界都保留 $R^\epsilon$，不假设 W。这里的 $\beta$ 是二荷衰减幂。

## 振幅固定时用一次与四次

先取 $n=1,2,3$。从单位平方半径出发按次序读取固定有限条普通桥，记联合质量为 $\nu$，共同末图为 $q$。指定其中一条的时间为 $T$。在 $q$ 的物理图上抽一张平面振幅 $r$，给定它后记角图平均为帽号。对一对不同点 $i,j$，设
$$
           H_n(i,j)=\widehat{z_i^n\bar z_j^n}/(q_i q_j)^n .
$$
由[双角比较](../reconnect/cluster.md#固定半径的两窗双角比较)及 $r_i^2\le q_i$，
$$
       H_n(i,j)^4\le (q_i q_j)^{-n} H_{2n}(i,j).
$$
确实无半径的角矩四次至多为双倍荷矩，显式半径留下 $(r_i r_j)^{2n}$。分配逆幂得
$$
  H_n(i,j)^2\le
   \big[(q_iq_j)^{-n/3}H_n(i,j)\big]^{2/3}
   \big[(q_iq_j)^{-n/3}H_{2n}(i,j)\big]^{1/3}.                     \tag{3}
$$
这样两种矩在每端都只需比所带荷数额外支付 $n/3$ 次逆幂。

固定 $m$ 对共 $2m$ 个点 $i_\ell$，彼此及到全部桥端的距离至少为 $c d\ge3$，$c>0$ 固定。对 $u=n,2n$ 有
$$
 \int\prod_{\ell=1}^{2m} T_{i_\ell} q_{i_\ell}^{-n/3}\,
    \mathbb E_{r\mid q}\!\left[\prod_{j=1}^m
                       H_u(i_{2j-1},i_{2j})\right]d\nu
       \lesssim_* \left[B_d\left(\frac{B_d}{\sqrt{a_d}}
                                   \right)^u\right]^{2m}.           \tag{4}
$$
这里及以下 $\lesssim_*$ 允许乘任给正幂 $R^\eta$，常数还可依赖 $c,m$。固定 $R$ 先取热力学上极限。

证明 (4) 时按[同一末图振幅上的多标记](../stair/terminal.md#多个标记使用同一份振幅)在角图上用 Ginibre 逐次合并。每点得到 $u$ 枚同号腿，各对内异号。将指定桥在 $2m$ 处依次切开，回原表时每处共 $u+2$ 枚腿，无同处自配。逆幂为 $q_i^{-u-n/3}$。在保持指定接法并固定全部重数后，$q_i$ 按单纯形份额服从 $\operatorname{Beta}(N/2+h,l)$，其中末图至少有 $h\ge u$ 次接合、已读路径 $l$ 次。各标记处条件独立。因为 $n/3\le1<N/2$，该负矩至多为 $C_{n,N}(1+h+l)^{u+n/3}$，可由[指定配对的重数界](../reconnect/edgecount.md#结论)在全部标记处吸收。已读接合数为零时按点质量一处理。

在[逐边指定配对 (1)](../returnpath/pair.md#结论)给每个标记半径 $\lfloor cd\rfloor$，普通外腿半径一。每根标记腿从其边分到 $C\sqrt{a_d}$，因为 $a_t\lesssim_c a_d$ 对 $t\ge cd$ 成立，另在每处付 $(C_c B_d/a_d)^{u+1}$。乘积即为 (4) 的价格。外腿重合可保留编号，只付常数。最后把 (3) 在全部 $m$ 对同时使用，对 $\nu$ 与 $r$ 的联合质量按 $2/3,1/3$ 作 Hölder，(4) 右侧的 $u$ 就换成 $4n/3$。

## 算子与任意时段

套用[条件角图上的有界核](../stair/terminal.md#条件角图上的有界核)，用其中的实对称半正定矩阵 $B_r^{\rm ang}$ 逐项支配 $H_n$，非相邻异点取等，且各项绝对值有界。这里 $B_r^{\rm ang}$ 与尺度函数 $B_h$ 无关。记
$$
       \lambda_D=\|\sqrt{T|_D} B_r^{\rm ang}\sqrt{T|_D}\|_{\rm op}.
$$
固定 $\delta>0$，选取同维格胞中 $\lambda_D/(d^\delta\mathcal U_{k,n}(d))$ 最大的一个。因 $\mathcal U_{k,n}$ 不减，任一边长 $l\le d$ 的子胞有 $\lambda_{D'}/\lambda_D\le(l/d)^\delta$。故[最大特征向量的分散](../arrival/pathnorm.md#用最大特征值排除集中)仍可用。对给定大 $m$ 取固定充分小 $c$，$cd\ge3$ 时有
$$
       \lambda_D^{2m}\le4\sum_{\rm 分离}\prod_\ell T_{i_\ell}
                   \prod_{j=1}^m H_n(i_{2j-1},i_{2j})^2 .
$$
右侧仅对当前 $D$ 内的分离标记求和，积分至多为 $C_{m,\delta}R^\delta\mathcal U_{k,n}(d)^{2m}$，因为位置数至多 $d^{2mk}$。$cd<3$ 时用迹上界。对所有格胞求并，取 $m$ 充分大即有任意负幂的联合例外。

最后照[去掉条件振幅](../stair/terminal.md#先求联合例外再去掉振幅)先把例外振幅在给定桥后的概率降至 $R^{-4}$ 以下，用全体有界核的粗算子上界 $O(R^3)$，得到 (1) 在振幅平均后的版本。由正半定性可合并固定条数的时钟。按[取任意时段](../stair/terminal.md#取任意时段)的切边与重新接回证明，对固定数目的完整停留区间之并作多项式求并。切口穿过同一停留内部时只需更改有界多个位置，外主块逐项至多乘固定常数，内主块用迹。对数时间用占时的 Beta 尾。预先减小 $\delta$ 即可。

对固定 $n>3$，在 $i,j$ 将 $q_i,q_j$ 恢复为一，使用[撤掉根半径 (1)](../overlap/interval.md#撤掉两根的平方半径)，$D_{n,q}(i,j)$ 和 $D_{3,q}(i,j)$ 分别与该恢复图上的 $K_n,K_3$ 相差固定倍数。由[非负源的 Newton 比较](../slow/quartic.md#在剩余背景上移动次数)，$K_n\lesssim_n K_3$，因 $K_1\le1$。故逐项比较到 $n=3$ 即可。由 $B_h\lesssim a_h\lesssim1/h$，$\mathcal U_{k,3}$ 一致有界。这一推广与 $n=1,2,3$ 一样只对每张矩阵使用同一个时段集。
