# 有隙条件预测的切向平方增量

**研究推导，待复核。** 取满足[联合谱锥](../../ward/flux/cone.md#联合谱的下界)的原格整层转移 $K$，层律 $\pi$。附加一份记录 $W$，参考律为 $\mu$，令 $Q=\pi\otimes\mu$。$K$ 及切向格步平移 $\tau_s$ 均保持 $W$ 不动。以下以 $cL$ 的正空隙和一个 $L^{1+\kappa}$ 密度界，得到[短标签检验](tangent.md#依赖远资料的短标签表)所需几乎二次的增量。允许预测的分母任意小。

## 比值

设 $0\le f_1\le f$，$\|f\|_{1+\kappa,Q}\le C$，$\kappa>0$。取 $n\ge cL$，记
$$
                 p=K^n f,\qquad p_1=K^n f_1,\qquad R=p_1/p ,
$$
在分母为零时任选 $[0,1]$ 值。则对任意 $\eta>0$ 有
$$
        \boxed{\qquad
          \int p\,|\tau_s R-R|^2\,dQ
                   \le C_\eta (s/L)^{2-\eta},\qquad 1\le s\le L.
              \qquad}                                                \tag{1}
$$
例如在负半空间的第 $-n$ 层以前给定额外资料或重权，若第 $-n$ 层与 $W$ 的密度为 $f$，$f_1$ 是再乘入一个同侧 $[0,1]$ 读数后的密度，则 $R$ 正是该读数给定第零层和 $W$ 的预测。

## 固定参数的二阶差分

取 $1<q<\min(2,1+\kappa)$，置 $D_s=1-\tau_s$，$r=s/L$。先证
$$
                    \|D_s^2 K^n f\|_q\le C_\eta r^{2-\eta}.         \tag{2}
$$
取 $B=r^{-A}$，$A$ 为足够大的固定数。$v=f\wedge B$ 有 $\|f-v\|_q\le C r^3$，适当选择 $A$ 即可。在 $L^2$ 上，由 $|e^{isp}-1|\le s|p|$ 及 $K=e^{-H}$、$H\ge c|p|$，
$$
           \|D_t^m K^n v\|_q
                    \le \|D_t^m K^n v\|_2
                    \le C_m B(t/L)^m
$$
对任意正整数 $m,t$ 成立。另一方面直接有 $\|D_t^j K^n v\|_q\le 2^j C$。由此对 $2\le j\le m$，
$$
           \|D_t^j K^n v\|_q\le C_m'\min(1,(B^{1/m}t/L)^j).
$$
确实，用[差分降阶](jump.md#逐阶降回一次差分)从 $j+1$ 降到 $j$，需要求和
$\sum_{l\ge0}2^{-lj}\min(1,(2^l a)^{j+1})$，以 $a=B^{1/m}t/L$，在 $2^l a=1$ 两旁分开即得。$B$ 在整次降阶中保持固定。取 $t=s$、$m>2A/\eta$ 即得 (2)。

## 加入微小正数

写 $b=K^n g$，其中 $g=f_1$ 或 $f-f_1$。对 $\delta=r^3$，
$$
    \begin{aligned}
     4\|\tau_s\sqrt{b+\delta}-\sqrt{b+\delta}\|_2^2
        &\le \int D_s b\, D_s\log(b+\delta)\,dQ\\
        &\le \|D_s^2 b\|_q\,\|\log(b+\delta)\|_{q/(q-1)} .
    \end{aligned}
$$
第一行由 $(x-y)(\log x-\log y)\ge4(\sqrt x-\sqrt y)^2$，第二行由平移分部求和。对数负部由 $3\log(1/r)$ 控制，正部由 $\|b\|_{1+\kappa}$ 控制。由 (2) 先取 $\eta/2$，再吸收对数，去掉 $\delta$ 的平方误差至多为 $\delta$。因此
$$
                   \|\tau_s\sqrt b-\sqrt b\|_2^2\le C_\eta r^{2-\eta}.
$$
最后令 $v=(\sqrt{p_1},\sqrt{p-p_1})$。$R$ 是 $v/|v|$ 第一坐标的平方。对任意两个向量，$|v|$ 乘其归一化向量之差至多是原向量之差的两倍，零向量处任选单位向量即可。对 $v,\tau_s v$ 应用并积分，得 (1)。
