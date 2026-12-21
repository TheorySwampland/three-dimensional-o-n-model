# 两种端距之间的严格单穿

**研究稿，待复核。** 取[近端响应上界](landing.md)中的列、尺度 $D,r$。固定充分大的 $L$，沿用[严格端段](peak.md#用首达得到线性总质量)的 $\mathcal D_l$ 与 $C_l$。按
$$
                   P_l=\frac{C_l}{\sqrt{l X_l}}
$$
定标。由该页 (1) 与普通二点和的固定倍增有 $P_l\lesssim 1$。下式对**不同**的两段在这个界上增加一个因子。对每个固定 $0<r\le D/16$，
$$
       \boxed{\qquad
          \limsup_R P_{\lfloor DR\rfloor}P_{\lfloor rR\rfloor}
                                  \ \le\ C_L\sqrt{r/D} .
       \qquad}                                                      \tag{1}
$$
这是原格点路径的估计。$P_l$ 中的任一条严格路在第零步离开平面，此后不能再次经过平面，哪怕那一段所费自然时间更小阶。

## 在同一格点接上第二条路

设 $d=\lfloor DR\rfloor,\ s=\lfloor rR\rfloor$。在 $u_1=0,\ |u|_\infty\le d$ 的每个点，平移过去一条 $\mathcal D_d$ 中的反读路，然后接上一条 $\mathcal D_s$ 中按法向反射的正读路。所得普通链仅在接合处经过这一层，因而从步列可读出 $u$ 和拆分。由[合并权 (2)](peak.md#同侧与异侧)的异侧情形，其权不小于两路的乘积。因此这些普通链的总质量至少
$$
                          (2d+1)^2 C_d C_s .                        \tag{2}
$$

取光滑非负窗 $f,g$，使 $f=1$ 覆盖这些起点除以 $DR$ 后的区域，支撑保持在 $\{-3<x_1<-1/2\}$，$g=1$ 覆盖相应终点区域。选窗只依赖 $L$。先按 $f(x/(DR)),g(y/(DR))$ 加权，不放其它归一化。总质量至多 $C_L d^3 X_d$，而 (2) 中的每条路都有 $|B_R-U_R|_2\le C_L r$。若 $C_Lr\le D/16$，由[近端响应 (1)](landing.md#结论)，
$$
   \limsup_R \frac{C_d C_s}{d X_d}
        \lesssim_L \frac rD \sqrt{\frac{\Phi(r)}{\Phi(D)}} .
$$
$\Phi(C_Lr)\lesssim_L\Phi(r)$ 用[径向尺度 (3)](whole.md#径向尺度)。同一尺度式及区间比较给出
$$
       \limsup_R \frac{X_d}{X_s}
                  \lesssim \frac{D^3 G(D)}{r^3 G(r)}
                  \lesssim \frac{\Phi(D)}{\Phi(r)} .
$$
将两式相乘，第二式只取平方根，再用 $\sqrt{d/s}\to\sqrt{D/r}$ 即为 (1)。其余比例用 $P_l\lesssim1$ 放大常数。

## 归一系数大的尺度

对所有 $D=2^j$、$j\ge0$ 共同取 $P_{\lfloor DR\rfloor}$ 的极限 $p_j$。任取 $\epsilon>0$，满足 $p_j\ge\epsilon$ 的指标集直径至多 $C_L(1+\log_+(1/\epsilon))$。事实上任意两个这样的指标间距为 $k$ 时，由 (1) 有 $\epsilon^2\le C_L 2^{-k/2}$。负指标也可同时纳入，只须令右端较大尺度小于一时使用相同选窗证明；上述比值论证没有用 $D\ge1$。

由于先取固定倍率再送格距到零，(1) 还没有给出 $s$ 固定而 $d\to\infty$ 的估计。若能对所有 $1\le s\le d$ 以 $(s/d)^\delta$、$\delta>1/4$ 取得一致上界，则由[严格端段 (3)](peak.md#用首达得到线性总质量)取 $s=1$ 即与 $X_d=d^{3/2+o(1)}$ 矛盾。这里用 $C_1>0$，它至少含一条一步路。仅靠 (1) 允许 $P_l$ 以 $l^{-1/4+o(1)}$ 的量级整体趋零。
