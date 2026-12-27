# 紧横窗光面能量的额外法向正则性

**研究推导，待复核。** 在[任一磁聚点](cluster.md)上，仍取 $H=P_u,\ p=P_v$，$V_t=e^{itK}$ 为右楔推进，$N$ 为相反零向旋转。$\mathcal C$ 表[推进高斯平均](gaussian.md#试验空间)后的制备空间。称 $w$ 有 $s$ 阶 $H$ 正则性并带全部 $p$ 权，若对每个非负整数 $m$ 都有 $(1+H)^s(1+p)^m w\in\mathcal H$。负阶读数先按对偶理解。

## 三分之四阶

若 $h$ 实光滑有界，$h'$ 紧支，$\eta\in\mathcal C$，则
$$
      \boxed{\quad
       (1+H)^s(1+p)^m P_h\eta\in\mathcal H
                              \qquad (s<3/4,\ m\ge0).
        \quad}                                                      \tag{1}
$$
若 $f$ 光滑紧支，则
$$
        \boxed{\quad
          |\langle Nw,P_f\eta\rangle|
                  \le C_{t,f,\eta}\|(1+H)^t(1+p)^4 w\|
                              \qquad(t>1/4)
        \quad}                                                      \tag{2}
$$
在两边有定义的向量上成立。故[物理自旋二重交换](spin.md#双交换)中紧支剖面的一端，$\mathcal W P_f\eta$ 也只需另一端付略高于 $1/4$ 阶的 $H$ 正则性和固定 $p$ 权。这里 $\mathcal W$ 表物理 Pauli–Lubanski 标量。

## 先用 $T_{yy}$ 代替两次微分

取左、右楔光滑局域制备 $B,A$，$w=B\Omega,\ v=A\Omega$。有
$$
 \begin{split}
    &2\langle Hw,P_hHv\rangle-\langle H^2w,P_hv\rangle
                                        -\langle w,P_hH^2v\rangle\\
    &\qquad=\tfrac14\int h''(y)
                \langle B\Omega,[T_{yy}(0,v',y),A]\Omega\rangle
                                                      \,dv'\,dy.    \tag{3}
 \end{split}
$$
用[两次法向微分](trace.md#二次矩及两次法向微分)及[逐聚点版](cluster.md#结论)。$h$ 两端的常值可不同，先加横向截止，因果带上一、二次横向导数均有共同上界，故可照用。右侧只在 $v'<-c_A$ 有支撑。在宽度 $L\ge1$、$-v'\sim L$ 的二进带，$y$ 窗固定。由[小光向动量平均 (5)](cluster.md#小光向动量的横向平均)，用其中 $\nu_{yy}=1$，得相应真空向量在 $H\sim M,\ p\sim N'$ 谱盒的范数至多
$$
        C_{j,h} L M^{3/2}(N')^{3/2}
                (1+LN')^{-j}(MN')^{-1/4}
       = C_{j,h} L^{-1/4}M^{5/4}
                             (LN')^{5/4}(1+LN')^{-j}.
$$
固定紧部可按 $L=1$ 算。乘 $(1+H)^{-5/4-\varepsilon}$ 后，对所有二进带可和。由[相反楔的换序 (2)](trace.md#因果支撑及大负时间)，另一端只需 $A B^*\Omega,A^*B\Omega$ 的 $5/4+\varepsilon$ 阶 $H$ 范数。$A,A^*$ 在这些图上连续，由平移的任意阶有界导数和插值。故 (3) 绝对值至多
$$
      C_{h,\varepsilon,A}
      \big(\|(1+H)^{5/4+\varepsilon}w\|
               +\|(1+H)^{5/4+\varepsilon}S'w\|\big) ,
                                                                    \tag{4}
$$
$S'$ 为左楔 Tomita 算子。常数只付 $A$ 的有限个平移导数的算子范数，支撑在共同楔内紧集时一致。

置 $\eta=V(G)v$。左侧三项在共同推进下有同一齐次度，因为 $H$ 两次、$P_h$ 一次。把右端高斯移到左端时只改 $G$ 一个实指数权。按[高斯消去 Tomita 图](gaussian.md#一槽图界)，(4) 可换成单槽的 $C\|(1+H)^{5/4+\varepsilon}w\|$。在左侧保留 $\langle H^2w,P_h\eta\rangle$，其余两项服从相同的界，因 $|P_h|\lesssim p$。左楔紧内光滑制备在 $H^2$ 图域中稠密，只需左楔循环性及 $u$ 负向半轴平移平滑。故
$$
          |\langle H^2 w,P_h\eta\rangle|
                            \le C\|(1+H)^{5/4+\varepsilon}w\|
$$
在 $\operatorname{Dom}H^2$ 上成立。谱定理即给 (1) 的 $m=0$。将 $p^m$ 移到原光滑制备上即得一般情形。常数只增加固定阶数的群平均导数。

## 一阶 $v$ 矩

[旋转式 (4)](opposite.md#旋转后用守恒)中 $D_{f'}$ 的光面权为 $-v'f'(y)$。此时取 $\nu_{vv}=2$ 得每个谱盒的相应真空上盖
$$
             C_{j,f}L^{-1/4}M^{1/4}
                                  (LN')^{9/4}(1+LN')^{-j}.
$$
在 $v'$ 的正、负半轴分别用与 $A$、$B$ 的类空交换，在零点附近可取有重叠的小区间分别换序，因两端均在楔内紧集。因此移动高斯后，$D_{f'}(w,\eta)$ 由 $C_t\|(1+H)^tw\|$ 控制，$t>1/4$。对另一项 $i[H,P_k]$，$k'=f-yf'$，在 $\langle Hw,P_k\eta\rangle$ 中把 $1-t$ 阶移到第二槽，用 (1)。$\langle w,P_k H\eta\rangle$ 自身有界。由 (4) 中的 $F_f$ 再移走 $\langle P_f w,N\eta\rangle$ 项，就有 (2)，测试域稠密性与[一槽图界](gaussian.md#一槽图界)相同。

## 对磁场向量的三分之四阶

(1) 也适用于 $\eta=V(G)\phi(f)\Omega$，其中 $f$ 是右楔内紧支 Gevrey 磁窗。更一般地，允许 $\phi(f)$ 换成有限磁词。证明利用有界近似的高次差分，避免在 (4) 中直接为一枚无界磁窗付能量代价。

先考虑 $\eta$ 来自磁酉有限乘积，所有窗在一个共同有界光滑 Gevrey 族内，参数绝对值至多一，支撑在右楔的同一内紧集。将乘积在庞加莱群上用宽度 $\epsilon$ 的紧支光滑核平均，核可有符号，积分一，并令任意预先指定阶以下的正次矩为零。则 (1) 在固定 $s,m$ 上的图范数代价至多 $C\epsilon^{-C_0}$，其中 $C_0$ 与消去的矩数无关。确实 (4) 只使用有限阶平移导数，移出 $p^m$ 也只需固定阶导数，作用于平均核只损失相应的负幂。对左侧其余项，$H^2\eta$ 等也可用平均导数。

欲取固定的 $n$ 次磁词，将每个槽的磁场用其指数在零点的一阶差分代替，步长同取 $\epsilon$，差分选任意高阶精度 $J$。各项系数至多 $C_{n,J}\epsilon^{-n}$。因而存在 $v_\epsilon\in\mathcal C$，满足
$$
 \begin{split}
        \|(1+H)^s(1+p)^m P_h v_\epsilon\|
                       &\le C_{n,J}\epsilon^{-C_0-n},\\
        \|(1+p)^{m+1}(v_\epsilon-\eta)\|
                       &\le C_{n,J}\epsilon^J .
 \end{split}
$$
第二行可先固定群参数，在真空上按[联合整向量](../modular/local.md#联合整向量)对每槽 Taylor；所需平移图范数只多付能量带的固定次幂。积分后在余下的固定磁词上用群参数的 Taylor 展开，有限词的各阶导数仍是光滑涂抹磁词，故消矩核给同阶误差。推进高斯带来的额外 $p$ 权只改变其线性指数项。磁窗所用 Gevrey 阶可取 $1<\sigma<1/d_+$，$d_+<1$ 为[磁点带上幂](../modular/local.md#两端留白)。

给定 $s'<s<3/4$，在 $H\sim M$ 的高带取 $\epsilon=M^{-\delta}$，先选 $\delta>0$ 足够小使 $s-\delta(C_0+n)>s'$，再选 $J$ 使 $\delta J>s'$。由 $|P_h|\lesssim p$ 及两式得到该带 $(1+p)^mP_h\eta$ 的范数至多 $C M^{-s'-c}$，某个 $c>0$。求和得 (1) 在 $s'$ 成立。此处只在能量带上取平均的近似列，不对 $N$ 的谱带作相同推断。
