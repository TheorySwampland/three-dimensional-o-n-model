# 在真实被动场下把无序带放大到两尺度的几何平均，带次幂损失

研究推导，待复核。三维最近邻 $N=3,4$，各向同性逆温 $\kappa$ 在正紧区间，场 $0<h\le1$ 沿被动轴 $Z$。仍用[正场宽度](width.md)的 $M=M_0,\ S=M/h,\ L_*=\mathbf E_0 D$。两活动轴普通键同增 $q$。存在常数 $C,c>0$，令
$$
        w(S,L_*)=
         \frac{c}{\sqrt{S L_*}}
                         \exp[-C\sqrt{\log(2+S)}] .
$$
在每个有限偶周期，
$$
 \boxed{\quad
    0\le q\le w(S,L_*)\quad\Longrightarrow\quad
       S\le\chi_q\le (1+Cq L_*)S,\qquad
         (1-CqL_*)M\le M_q\le M .
          \quad}                                                   \tag{1}
$$
以各向同性正场周期极限取 $S,L_*$ 时，同样有
$$
       \boxed{\quad Q_h(\kappa)\ge w(S,L_*) .\quad}                 \tag{2}
$$
特别每个固定 $\epsilon>0$ 都有 $Q_h(\kappa)\gtrsim_\epsilon S^{-1/2-\epsilon}L_*^{-1/2}$，不要求很小的 $\chi_2$ 或其它近临界假设。$S/L_*$ 有固定幂下界时给实际幂次增益。$S/L_*$ 增长慢时，应与[单强轴对数带](splitwidth.md)及[基本下界](../stream/torque.md)取大。没有在 $S/L_*$ 任意大时得到 $Q_hL_*$ 的统一正下界。

## 保持一次矩

四分量取实际两根强轴 $s=q$，三分量取[分离图](splitwidth.md#先将两活动轴分开)的单强轴 $s=2q$。用 $\chi(s),M(s)$ 记所选图的活动强轴 $X$ 行和与被动磁化。$d(s)=1+\mathbf E_s D$ 用 $\Sigma,\Sigma$ 权的真实强轴路。由[两种强度下保留的场端原式](splitwidth.md#单强轴的带衰减一次矩)，令 $r=\log(1+s/\kappa)$，则
$$
          \chi(s)\mathbf E_s e^{-rD}=M(s)/h,\qquad
          \chi(s)\mathbf E_s[D e^{-rD}]\le S L_* .
$$
同时 $\chi(s)\ge S,\ M(s)\le M$。其中四分量第二式见[被动圆周的和角](width.md#一阶衰减的上界)。在 $\chi(s)\le 2S$ 时，用[有序三访的周期矩](../targetclock/volume.md)及[单强轴扩张 (3)](solo.md#三维全周期)在 $p=2$ 的版本，有
$$
 \begin{aligned}
       d(s)
        &\le 1+L_*+r\,\mathbf E_s D^2\\
        &\le 1+L_*+
             C_1s\,\exp(C_1\sqrt{\log(2+S)})\,d(s)\sqrt{S d(s)} .
 \end{aligned}                                                       \tag{3}
$$
同一张图还满足
$$
     1-\frac{M(s)}{h\chi(s)}\le C_2 s\,d(s).
$$
由[起点步数](../disorder/duration.md)有 $L_*\gtrsim1,\ L_*\lesssim S$。取 $C$ 充分大及 $c$ 充分小，则 $s\le 2 w(S,L_*)$、$d(s)\le2(1+L_*)$ 时，(3) 末项至多 $d(s)/4$，后一式右端至多 $1/4$。从 $s=0$ 连续增大参数，不能首次到达 $d(s)=2(1+L_*)$ 或 $\chi(s)=2S$，因为在其一第一次到达处两式都给严格的小量。有限图的连续性可直接用正项实配对到所有阶的一致收敛。于是全段 $d(s)\lesssim L_*$，后一式改为 $C s L_*$，代入 $\chi(s)\ge S,\ M(s)\le M$ 即得 (1)。三分量用 $S\le\chi_q\le\chi(2q)$ 和 $M\ge M_q\ge M(2q)$ 夹回，未使用单强轴有序反推原图有序。

固定 $\kappa,h$ 后，起点量有有限正的热力学极限。任意严格在 (2) 宽度内的参数，其 $\chi_q$ 在充分大周期上一致有界，由[真实活动场割线](../stream/torque.md#保留被动场和撤去被动场)得活动磁化为零。这就证明 (2)。

这里比[主动场窗口](align.md)多付了 $\exp(C\sqrt{\log(2+S)})$。两个场的位置不能交换，该页需要较强块内有实场且另一块有两根等强空轴。若只盼从 (3) 去掉这一因子，要解决的是真实路二阶矩除以 $d(s)\sqrt{S d(s)}$ 的上界，且仅在 $d(s)\asymp L_*$ 的图上需要。
