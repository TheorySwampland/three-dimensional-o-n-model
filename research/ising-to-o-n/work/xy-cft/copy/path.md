# 分段的楔内移与共同能量上界

**条件定理，研究推导待复核。** 三维自由零场 XY 在 $\beta_\chi$ 取 [W](../normalization.md)。用[物理热步](../weakform/probe.md)的
$$
 \mathcal M=M(\{u>0,v<0\}),\quad H_0=P_u,\quad p=P_v,\quad
 k=P_y,\quad Q_0=P_{y^2},\quad
 A_b=e^{-ibH_0} e^{-iQ_0/b},\quad U_b(t)=A_{be^t}^*A_b .
$$
$J,\Delta_W$ 为 $\mathcal M$ 的模共轭、模算子，
$V_r=\Delta_W^{-ir/(2\pi)}$ 为推进。$G_t$ 为保持楔的物理伸缩
$(u,v,y)\mapsto(e^{2t}u,v,e^t y)$。取 $b,t>0$，记
$$
        \tau_t=1-e^{-t},\qquad
        W_b(t)=G_{-t} U_b(t),\qquad
        \overline W_b(t)=J W_b(t)^* J .
$$
上横线只表示此处定义的第二种酉。

## 结论

允许以下三种单步酉及长度。
$$
 \begin{array}{c|ccc}
        &e^{iuH_0}&W_b(t)&\overline W_b(t)\\ \hline
    \text{长度}&u& b\tau_t & b\tau_t
 \end{array}
 \qquad (u,b,t>0).
$$
令 $\mathcal P_a$ 为所有总长度 $a$ 的有限乘积，$a>0$。定义
$$
   \mathcal N_a^+=\bigcap_{P\in\mathcal P_a}P\mathcal M P^*,
       \qquad
   \mathcal N_a^-=\bigvee_{P\in\mathcal P_a}P\mathcal M P^* .
$$

* 有非负自伴 $D_-$，使 $\mathcal N_a^-=e^{iaD_-}\mathcal M e^{-iaD_-}$。它与 $H_0$ 强交换，且 $D_-\le H_0$。
* 若某个 $\mathcal N_a^+$ 在真空上循环，则有非负自伴 $D_+$，使 $\mathcal N_a^+=e^{iaD_+}\mathcal M e^{-iaD_+}$，与 $H_0$ 强交换且 $D_+\ge H_0$。
* 上述 $D_\pm$ 的谱投影与所有单步酉对易。对[正向热步](../weakform/probe.md#横向自由因子)
$$
       F_b^0(t)=e^{Q_0/(be^t)}e^{-b(e^t-1)H_0}e^{-Q_0/b}
$$
有
$$
     \boxed{\quad
        e^{-2b\tau_tD_+}\le F_b^0(t)^* F_b^0(t)
                         \le e^{-2b\tau_tD_-} .
              \quad}                                                \tag{1}
$$
左侧用交代数循环性，右侧只需 W。
* **交代数在真空上的循环性即推出全阶磁共形**。还可只要求相应实空间交的复张成闭包包含一枚磁向量，见[不用循环性的版本](pathreal.md)。

不要求 $D_+\le C H_0$、压强估计、角向算子实现或任意闭形式的交换子上界。尚未证明所需的交条件。第一条允许 $D_-=0$。

## 两个半侧模包含

$U_b(t)$ 共轭使右楔内移，见[抛物线剖面](../modular/drift.md#逐步传递剖面)。$G_{-t}$ 保持楔。故 $W_b(t)$ 保持真空且使右楔内移，取对易代数再作模共轭，$\overline W_b(t)$ 也如此。推进共轭将 $u,b$ 乘 $e^r$，$t$ 不变，对上横线也成立，因 $J$ 与推进对易。

同一种步可以分解为任意两段指定正长度之和。对 $W_b$ 用
$$
       W_b(t+s)= W_{b e^{-t}}(s) W_b(t),\qquad
          b\tau_{t+s}=b e^{-t}\tau_s+b\tau_t .                      \tag{2}
$$
这由 $U_b(t+s)=U_{b e^t}(s)U_b(t)$ 和
$G_{-t}U_c(s)G_t=U_{c e^{-2t}}(s)$ 得到。对上横线将次序反过来。去掉几何伸缩使长度可加。

两个代数列都随 $a$ 不增。对并，较长路径用 (2) 在指定位置断开，去掉右端，所得像只会更大。对交，每条短路径可以在右端再延长。又
$$
                 V_r \mathcal N_a^\pm V_{-r}
                       =\mathcal N_{e^r a}^\pm .
$$
并代数标准，交代数在相应循环性下也标准，由推进一处循环即处处循环。于是按[半侧模包含 (4)](../action/horizon.md#半侧模包含)，这里取指数正号和相反的模时间方向，有
$$
    \mathcal N_a^\pm=e^{iaD_\pm}\mathcal M e^{-iaD_\pm},
       \qquad D_\pm\ge0,\qquad V_r D_\pm V_{-r}=e^r D_\pm .
$$

## 代数包含与收缩分解

任一保真空且共轭使右楔内移的酉 $B$ 都保持楔标准实空间。故 $B$ 保持 Tomita 算子 $J\Delta_W^{1/2}$ 的域，且
$\Delta_W^{1/2}B=JBJ\Delta_W^{1/2}$ 在此域成立。因而
$V_z B V_{-z}$ 在 $0\le\Im z\le\pi$ 有收缩延拓，先在模谱紧支配对上作上下边的三线估计即可。记其中点 $z=i\pi/2$ 值为 $B_{\rm h}$。对乘积有 $(B_1 B_2)_{\rm h}=(B_1)_{\rm h}(B_2)_{\rm h}$，由实轴唯一性得到。因此若两份这样的酉满足
$\operatorname{Ad}B_1(\mathcal M)\subset\operatorname{Ad}B_2(\mathcal M)$，对 $B_2^*B_1$ 使用延拓，得
$$
           (B_1)_{\rm h}=(B_2)_{\rm h} C,\qquad \|C\|\le1.           \tag{3}
$$
中点值具体为
$$
      (e^{iu H_0})_{\rm h}=e^{-uH_0},\qquad
      (e^{iaD_\pm})_{\rm h}=e^{-aD_\pm},\qquad
      W_b(t)_{\rm h}=G_{-t} F_b^0(t),\qquad
      \overline W_b(t)_{\rm h}=W_b(t)_{\rm h}^* .
$$
第三式见[楔带中点](../weakform/probe.md#两个模共轭)，末式将上边值 $V_r J W_b(t) J V_{-r}$ 取伴随再把参数虚部反射即可。特别两种单步成对出现，不需要先定义一串无界增长指数的乘积。

## 动态包含变成谱三角性

若 $B$ 为长度 $u$ 的任一单步，则在路径左端添上它给
$$
       \operatorname{Ad}B(\mathcal N_a^-)\subset\mathcal N_{a+u}^-,
          \qquad \mathcal N_{a+u}^+\subset
                            \operatorname{Ad}B(\mathcal N_a^+).
$$
由 (3) 得
$$
       B_{\rm h} e^{-aD_-}=e^{-(a+u)D_-} C_{a,u}^-,
       \qquad e^{-(a+u)D_+}= B_{\rm h} e^{-aD_+} C_{a,u}^+ .         \tag{4}
$$
$a=0$ 时取 $\mathcal N_0^\pm=\mathcal M$，同样有效。特别，取
$B=\overline W_b(t)$、$a=0$，两式各自乘右边的伴随得 (1)。

先取 $D=D_-$。对 $v$ 支在 $D\le L$，第一式代入 $e^{aD}v$，得
$$
      \|\mathbf1_{D>L+\epsilon} B_{\rm h}v\|
             \le e^{-(a+u)(L+\epsilon)+aL}\|v\| .
$$
送 $a\to\infty$ 得 $B_{\rm h}$ 保持每个 $D\le L$ 子空间。单步中点值对伴随封闭，故得强交换。

再取 $D=D_+$。由 (4) 第二式在 $a=0$，$B_{\rm h}$ 的值域包含 $e^{-uD}$ 的像，故稠密。同样 $B_{\rm h}^*$ 有稠密的值域，因为单步中点值对伴随封闭。因此两者都单射。取 $w$ 支在 $D\le L$，第二式代入 $e^{(a+u)D}w$，有
$$
       w=B_{\rm h} w_a,\quad w_a=e^{-aD} C_{a,u}^+ e^{(a+u)D}w,\quad
       \|\mathbf1_{D>L+\epsilon}w_a\|
                       \le e^{-a\epsilon+uL}\|w\| .
$$
故 $w_a$ 与 $a$ 无关，记为 $w'$。 由上式 $w'$ 仍支在 $D\le L$，且 $B_{\rm h}^{-1}$ 限于此谱段有界，取 $a=0$ 即可。对 $B_{\rm h}^*$ 做同样处理。于是这两份逆在该谱段的限制互为伴随且都单射，故各自的值域在该谱段稠密。由 $B_{\rm h}$ 的有界性知 $B_{\rm h}$ 保持该谱段，对伴随同理，强交换得证。

最后，从中点值与 $D_\pm$ 强交换也得原酉与之强交换。因 $V_r$ 同比伸缩 $D_\pm$，中线上任一点的值 $V_r B_{\rm h}V_{-r}$ 都与其谱投影交换。由全纯唯一性及边值连续性，实轴也成立。

## 由共同上界得到共形

取 $B=e^{iuH_0}$ 和 $a=0$ 的 (4)，由已证的强交换得到
$D_-\le H_0\le D_+$。两份差都给正向包含，因为 $a=0$ 的原包含即能移过相应酉。由 (1)，任一 $v\in\operatorname{Dom}\sqrt{D_+}$ 有
$$
 D_t^0[v]:=\lim_{b\downarrow0}
            \frac{\|v\|^2-\|F_b^0(t)v\|^2}{2b}
              \le \tau_t D_+[v].
$$
取一份[右楔内的非负磁窗](../weakform/probe.md#物理测试) $\xi$，按
$v_n=\mathbf1_{D_+\le n}\xi$ 截断，则 $v_n\to\xi$ 于 $H_0$ 形式图，且
$\sum_{m\ge1}e^{-(1-2d)m}D_m^0[v_n]<\infty$。由[物理热读数的纤维分解 (4)](../weakform/probe.md#横向自由因子)，每个 $v_n$ 在几乎每个 $p,k$ 纤维都满足[单磁输入的图闭包](../weakform/trace.md#结论)中的可和条件。取子列使纤维的质量形式图几乎处处收敛，因 $H_0=(k^2/4+H)/p$，在 $p$ 的正紧谱带即可如此做，再可数穷竭。又 $\xi$ 在正测度的纤维上是纯磁且磁迹非零，见[单磁纤维](../weakform/probe.md#在一份质量纤维上取非零迹)。故该处的图闭包判据给出全阶磁共形。
