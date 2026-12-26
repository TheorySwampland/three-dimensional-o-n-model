# 用叶模长的演化控制放大偏移的角斜率

**研究推导，待复核。** 沿用[整枝记录](stream.md)和[两段支链](strand.md)。在 $0\le\theta\le\pi/2$ 固定转角，记 $\nu=\nu_\theta$。用 $p_s,m_s$ 表 $\nu,\mu$ 投到 $\mathcal R_s$ 的律。原点和中央模长及两平面外原坐标在时间 $s$ 不动，其余变量是两层叶模长 $T_i,T'_i$。下文的梯度和散度只对后者取。记 $I_b=[b/2,b]$，$L=\log(1/t)$，$b=t^\delta$，$0<\delta<0.01$。支链下标 $i$ 总带一条指定原边，求和按全部边端进行。固定 $0<u\le1/2$。用 $a=a_{s,u}$ 表第一层角增压，令
$$
          U_i=\partial_{\log k_i}a,\qquad
          V_i=\partial_{\log c_i}a .
$$

## 结论

$C$ 可随固定的重采常数与 $\delta$ 改变。有限周期图上一致有
$$
   \boxed{\qquad
      \frac1n\int_{I_b}
                \mathbb E_{p_s}\sum_i U_i\min(U_i,b^{-1})\,ds
          \le C\,[g_n(u)+t].
         \qquad}                                                    \tag{1}
$$
这里用未除以区间长度的时间积分。关键是对任意大的 $U_i$ 仍保留 $U_i/b$ 这一项。相邻两段的次数都能很大，普通漂移有界不意味着偏移漂移有界。

## 叶路径的两种分部

先说明重采后的噪声。$W=(B_i,B'_i)$ 是一处边端的四维布朗坐标，$\chi_W$ 是[重采时的截断](stream.md#标记与重采)。可以取 $\chi$ 为一个光滑函数的平方。固定其余坐标后，$\nu$ 对该份 Wiener 律的条件密度写成归一化的 $\chi_W H(W)$。在 $\sup |W|\le K_B$ 上，$H$ 的最大与最小值之比至多二，并且
$$
            |D_l\log H|\le C L^C\qquad (0<l<b).                    \tag{2}
$$
$D_l$ 指布朗增量方向的导数，即沿 $W(v)\mapsto W(v)+\int_0^v f(l)\,dl$ 的导数写作与 $f$ 的积分配对。

可先保留重采标记、换掉的旧数据和旧箭头表。若该边已换，新的 $H$ 对此坐标是常数。未换时，转角取逆后，旧中央及原点固定，未换的旧末端总数至多 $K_N$。$W$ 在旧倾斜分子中只通过
$$
                  T_i(b)^{M_i}\exp(-m_i^2\tau_i/2)
$$
出现。这里 $T_i,\tau_i$ 用逆转后的旧资料。旧叶模长在 $[1/2,2]$，$|D_l T_i(v)|\le\mathbf1_{l\le v}$。故该项的对数导数至多 $C(K_N+b K_N^2)$，对整条路径的上确界范数也有相同的对数 Lipschitz 界。旧普通角分母对末边强度的对数导数是普通次数均值，至多 $k_i$；对 $\tau_i$ 的导数用普通 $m_i^2$ 均值的一半，至多 $C(k_i+k_i^2)$。确实普通角链在给定径向轨道后仍有真实角积分，末边一、二次微分的下降阶乘矩至多为 $k_i,k_i^2$。因 $k_i\le2K_C$，得到 (2)。上述界乘 $K_B$ 趋于零，故得密度比界。非负项积分或混合后仍有这些界，重采的保留概率或新采密度都含同一份 $\chi_W$。条件中不必保留标记。

记 $D_l\log(\chi_W H)$ 为 $d_i(l)$，在零密度处置零，带进同一边端的四根实分量。于是
$$
    |d_i(l)|\le C L^C+J_i,\qquad
    J_i=\frac{C}{K_B}\,
      \frac{|\chi'(\sup|W|/K_B)|}{\chi_W},
       \qquad
    \mathbb E_\nu[J_i^2\mid\text{其余坐标}]\le t^{40}.                \tag{3}
$$
末式用 $(\chi')^2/\chi$ 有界、导数支撑在 $\sup|W|\ge K_B/2$、布朗最大值的高斯尾和前述条件比较，必要时增大固定的 $C_1$。布朗上确界求导只需其增量导数范数至多一。可先用有限时间网格上的最大值，梯度在达到最大值的一个时刻取单位方向；送网格加密，用有界导数的弱极限即可。一般路径分部也可如此证明，将 $\tau_i$ 暂换为 Riemann 和，在截断支撑上各导数有上述共同界。下文只用 Wiener 积分的一次分部。

令 $\mathcal F_s$ 读到原自旋、中央向量和两层到时刻 $s$ 为止的噪声。记
$h_i(s)=\mathbb E_\nu[d_i(s)\mid\mathcal F_s]$，可取可预测版本（关于 $ds\,d\nu$）。在 $\nu$ 下各布朗坐标的漂移为 $h$，且
$$
        \mathbb E_\nu\int_0^b\sum_i |h_i(s)|^2ds
                             \le2D(\nu\Vert\mu)\le Cnt^2.           \tag{4}
$$
事实上对有界的可预测阶梯函数 $f$，用各噪声增量的普通高斯分部，早于该增量的系数不被求导，得到 $\mathbb E_\nu\int f\cdot dW=\mathbb E_\nu\int f\cdot h\,ds$。因此减漂移后是连续鞅，二次变差由绝对连续性不变。在 $\mu$ 下用 $\int f\cdot dW-\frac12\int|f|^2ds$ 作熵试验，再对上述 $f$ 优化，即得 (4)。

另一个分部只在固定的 $s$ 作。若把 $B_i(s)$ 平移 $w$ 而保留该时刻前的布朗桥和以后的增量，则 $B_i(v)$ 平移 $(v\wedge s)w/s$，对密度的对数导数是 $s^{-1}\int_0^s d_i(l)\,dl$ 的相应项。由 (3) 同样至多为 $CL^C+J_i$。此式在给定原自旋、中央和其它噪声后由普通高斯平移得到，故也适用于下面从平面直角坐标切到极坐标时的径向导数。

## 径向方程

记 $M_{k_i,v},M_{c_i,v}$ 为给定记录后的角图在偏移 $v$ 时两段总箭数的均值。定义
$$
  d_{0,i}=\frac1{2T_i}+M_{k_i,0}/T_i,\qquad
  w_i=U_i/T_i,\qquad z_i=V_i/T_i .
$$
第二层加入自己的普通漂移，两项差 $w,z$ 则取零。由角配分微分，$\nabla a=w+z$。对 $s>0$ 有
$$
 \begin{aligned}
    \partial_s m_s&=\tfrac12\Delta m_s-\operatorname{div}(m_s d_0),\\
    \partial_s(m_s e^a)&=\tfrac12\Delta(m_s e^a)
                       -\operatorname{div}(m_s e^a(d_0+w)),\\
    \partial_s p_s&=\tfrac12\Delta p_s
                       -\operatorname{div}(p_s(d_0+v)).
 \end{aligned}                                                       \tag{5}
$$
在第三式，$v$ 是下列投影漂移之差。令 $e_i=Z_i(s)/T_i$，实内积写作点积，有
$$
       v_i=\mathbb E_\nu[e_i\cdot(A_i\bar C+h_i^{(1)}(s))
                                         \mid\mathcal R_s]
                             - M_{k_i,0}/T_i ,                      \tag{6}
$$
$h_i^{(1)}$ 取对应平面的两维漂移。由[叶定义 (1)](stream.md#基准与偏移)和 (4) 作径向 Itô 分解即得。基准的同一分解只需取 $h=0$，普通角条件均值恰为 $M_{k_i,0}/T_i$。第二式也可先不积叶角：按[末端高斯密度](../response/trace.md#细分边与记录律)将偏移放在末边，给定原角和中央角后，末端平面高斯密度取复化常漂移，直接微分仍满足前向热方程。对径向测试分部再积角时，径向漂移的分子恰为对末边强度求对数导数除以 $T_i$。这步可对固定原模长与中央模长作，从而无需全空间的复概率。亦可直接微分
$T_i s^{-1}\exp[-(T_i^2+1)/(2s)-s|A_i C|^2/2]$
乘角配分的密度。

令 $D_i^s=\partial_{T_i}\log(p_s/m_s)$，其余分量同理。支撑上对几乎处处的 $s\in I_b$，
$$
  |v_i|+|D_i^s|\le C L^C+C\mathbb E_\nu[J_i\mid\mathcal R_s].        \tag{7}
$$
第一项用 (6)、(3)。在投影密度上用本页的布朗桥平移分部，再给定 $\mathcal R_s$ 取期望。除了 (3) 所给的导数，剩下的径向对数导数为
$$
          \frac1{T_i}-\frac{T_i}s+\frac{\Re e_i}s
                                  +e_i\cdot(A_i\bar C).
$$
前两项在两份密度之差中消去。实际律上 $1-\Re e_i\le C(K_B+bK_C)^2$。基准条件均值中 $1-\mathbb E\Re e_i\le C/c_i$，因为给定其余角后，该角受到大小 $c_i$ 的场和至多 $k_i$ 的另一场，合场偏角至多 $C k_i/c_i$，且一阶与零阶 Bessel 系数比至少为 $1-C/c_i$。此处 $k_i^2\le C L\ll c_i$。故剩余差为 $O(L^C)$，得到 (7)。

## 实际漂移的平方预算

有
$$
        \int_{I_b}\mathbb E_{p_s} (|v|^2+|D^s|^2)\,ds\le Cnt .       \tag{8}
$$
为证 $v$，只需在 (6) 去掉 $h$ 后估计。用 $G$ 表普通角对数配分，视全部对数键强为独立变量。记 $H_i=k_i\cos(\arg A_i-\eta_i)$。对任意 $\mathcal R_s$ 可测的 $|l_i|\le1$，在基准条件角律内测试 $y\sum_i l_i(H_i-M_{k_i,0})$，$0<y<1/4$。把各端强乘 $1+y l_i$ 计算矩母函数。因 $\log(1+y l_i)\le y l_i$ 且普通均值非负，中心化对数矩母函数至多
$$
            G(\mathbf a+2y\mathbf1)+G(\mathbf a-2y\mathbf1)
                                                 -2G(\mathbf a),    \tag{9}
$$
其中 $\mathbf a$ 表全体对数键强，包括 $c_i$。事实上普通图的对数参数 Hessian 逐项非负，异点用 Ginibre，同点是次数方差。所以在任一逐项不超过 $2y$ 的正负扰动段上，各偏导都夹在同进度的两条共同平移段之间，沿段积分得 (9)。

对 (9) 按 $p_s$ 取期望，将所有 $T$ 同乘 $e^{2y}$ 或 $e^{-2y}$。两种变换后相对 $m_s$ 的熵都非负。对 $\log T$ 坐标，基准对数密度除不变项为
$G+\sum (2\log T_i-T_i^2/(2s))$，所以 (9) 的平均至多 $2D(p_s\Vert m_s)+Cny^2/s$。由条件角熵不超过全熵，选 $l_i$ 为相应条件均值差的符号，取 $y=t\sqrt s$，得这些绝对差之和的期望至多 $Cnt/\sqrt s$。除以 $T_i$ 后逐项又至多 $C K_C$，在 $I_b$ 上积分，因 $K_C\sqrt b$ 有界，即得 $v$ 的预算。

对 (5) 的第一、三式使用相对熵耗散，
$$
    \frac d{ds}D(p_s\Vert m_s)=
         -\tfrac12\mathbb E_{p_s}|D^s|^2+\mathbb E_{p_s}v\cdot D^s .
$$
这里仅叶变量变化，固定记录的边缘不变。为说明分部，可先给定这些不变资料，在 $T\in(1/4,3)$ 的积盒内作弱式。$p_s$ 支撑离边界有正距离，$m_s$ 光滑严格正，(7) 给出对数比的加权平方可积性。用 $p_s/m_s+\epsilon$ 代替比值作熵微分，再送 $\epsilon$ 至零即可；时间上可先用差商平均。具体地，有限图固定不变资料后 $p_s$ 在此盒内有界：给定原自旋、中央后，逐枝使用 (2) 的条件路径密度上界，再用平面高斯密度的径向界。故该比值有平方可积的空间弱导数，时间导数由 (5) 在一阶 Sobolev 空间的对偶内平方可积，正则化后的链式法则可用光滑逼近。取回给定资料，用 Cauchy 和起点熵 $O(nt^2)$，得 (8)。

## 相消与大读数

从 (5) 逐项相减得
$$
 \begin{aligned}
 \frac d{ds}\mathbb E_{p_s}a
 &=\mathbb E_{p_s}\left[
    -\tfrac12\sum_i\frac{U_i^2-V_i^2}{T_i^2}
                        +v\cdot(w+z)-D^s\cdot z\right].             \tag{10}
 \end{aligned}
$$
确切地，$\partial_s a+\frac12\Delta a+d_0\cdot\nabla a$ 等于
$m_s^{-1}\operatorname{div}(m_s z)+(|z|^2-|w|^2)/2$。对散度余项分部即出现最后一项，不能把非基准态换成平衡律。固定图上可在上述盒内计算，固定资料时各角配分光滑，必要时给测试乘一个在支撑邻域恒为一的截断。

置 $\Phi_i=U_i\min(U_i,1/b)$。取 $t$ 充分小，[重采支撑 (5)](stream.md#标记与重采)上 $k_i\le C\sqrt L$，$c_i\ge1/(2b)$。由[强键的斜率 (4)](strand.md#强键的斜率)，有 $0\le V_i\le U_i$ 及
$$
         (U_i^2-V_i^2)/T_i^2\ge c_*\Phi_i-C e^{-c/\sqrt b}
$$
其中 $c_*>0$ 固定。指数小余项乘 $U_i$ 时，$U_i\le1$ 可直接估计，$U_i>1$ 可吸收。$U_i\le1/b$ 时，(10) 后两项逐端用 Cauchy 至多付 $c_*\Phi_i/4+C(|v_i|^2+|D_i^s|^2)$。$U_i>1/b$ 时，用 (7)，$L$ 的固定幂乘 $U_i$ 可直接吸收于 $c_*\Phi_i/4$。

还须支付 $\sum_i\mathbb E_\nu J_i U_i$。固定除该份 $W$ 外的坐标。$U_i\le M_{k_i,u}$，后者在所有保留的 $W$ 之间至多差固定倍，因为只有对应的 $k_i,c_i$ 同乘一个因子，$1/2\le T_i\le2$，用[单端比较 (3)](strand.md#单向计数的尾)。故 (3) 给
$$
     \sum_i\mathbb E_\nu J_i U_i\le C t^{20}
                            \sum_i \mathbb E_\nu M_{k_i,u}
                               \le C n t^{20}(1+\sqrt L).
$$
末步在固定表上对全部末端次数求和，普通箭头的相应指数矩对数至多 $Cn\sqrt L$，因为只把各 $k_i$ 乘 $\mathrm e$，用普通角作用估计。偏移箭头相对普通箭头的熵至多 $a_{s,2u}$，而任意 $r\le1$ 有
$\mathbb E_{p_s}a_{s,r}\le n g_n(r)+Cnt^2$，由[记录的归一化和熵](stream.md)即得。

最后对 (10) 积分，左端用 $a\ge0$ 及起点的 $\mathbb E_{p_{b/2}}a\le n g_n(u)+Cnt^2$，再用 (8)，证得 (1)。
