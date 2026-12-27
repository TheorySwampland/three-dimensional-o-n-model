# 整步矩阵在漂移理想中的解析表达

**研究推导，待复核。** 保留[移动插入的更新](era.md)、[整周期折回](atlas.md#幂次和尾)与[有界系数的漂移理想](germ.md)。记 $b_0=\log B$、$\ell=\log b=d b_0$，$r$ 为磁三次秩。只在不变子表上计算，真空保留。写 $p$ 为此时的模板指标数。$X_s(y)$ 在本页表示下述有限组**序列读数**，并非字母检测柱。

## 取一个周期的序列

用 $[i]$ 表 $i$ 除以 $d$ 的 $0,\ldots,d-1$ 余数，$j(i)=(i-[i])/d$。在 $a=0,\ldots,d-1$ 取
$$
       C_a=C(a b_0),\qquad
                M_{a,n}=M_n(a b_0),\qquad
        X_s(y)=(C_a,M_{a,n})_{0\le a<d,\ n\ge1},
$$
设 $\|M\|=\sup B^{(3+4\delta)n}\|M_{a,n}\|$。必要时把 $4\delta$ 稍减，保持严格余量。$X_Q$ 表各相位均取基点读数的序列。由[周期表的共同界 (1)](atlas.md#读数)，$X_s$ 的各次有界，$X_s(0)\to X_Q$。固定 $n$ 的收敛只用实际极限及端点的归一，余尾用该处的严格余量。

在 $X_Q$ 的固定复邻域有解析矩阵
$$
          \mathcal A_a(X)\in\mathbb C^{p\times r},\qquad
          \mathcal L(X)\in\mathbb C^{r\times r},\qquad
          J_{\rm c}\mathcal A_0=1,\quad
                         \mathcal L(X_Q)=1 ,
$$
实输入上为实。在真实时刻有一致可逆的形式矩阵 $R_s(y)=J_{\rm c} U(0)$，$U$ 见[外行更新](era.md)。则
$$
 \boxed{\begin{aligned}
       U(a b_0) &\equiv\mathcal A_a(X_s(y)) R_s(y),\\
       R_s(y)(1+\partial_y f_s(y))R_s(y)^{-1}
                      &\equiv \mathcal L(X_s(y))
                                            \pmod{\mathcal I}.
 \end{aligned}}                                                       \tag{1}
$$
特别地，给出的漂移乘子在每一预定阶均有共同上盖，不要求 $1/|u_s|$ 有界。$D f_s$ 的全部方向都进入第二行，未把它局限到漂移零集的切线。

## 归一方程的逆

对每个独立的序列 $X$，令
$$
               A_{a,n}(X)=B^{3n} M_{a,n} C_{[a-n]}^{-1} .
$$
要求未知矩阵 $T_a,L$ 满足
$$
 \begin{aligned}
       T_a &= \sum_{n\ge1}
                  A_{a,n}(X)\,T_{[a-n]} L^{j(a-n)},\\
                           J_{\rm c} T_0 &= 1 .
 \end{aligned}                                                       \tag{2}
$$
在 $L$ 近单位的固定复球，负幂至多有任意预先选定的小指数增长，因而级数正常收敛。基值 $A_{a,n}=A_n$ 不随 $a$ 变化，模板系数是[真实齐次列的基点预解](homogeneous.md#一份准确的齐次列)含真空时的版本。记
$$
         H(z)=1-\sum_{n\ge1}A_n z^n .
$$
在 $|z|=1$ 上只可能 $z=1$ 有核，核维数 $r$，$H^{-1}$ 至多单极，见[低带预解](../copy/memory.md#基点的离散谱)。真空部分为与三次不相同的实倍率，故可同样保留。取 $p\times r$ 矩阵 $T_*$ 为该核的基且 $J_{\rm c}T_*=1$。取任一左核基 $\Pi$，则 $\Pi H'(1)T_*$ 可逆。否则有非零核向量 $u$ 使 $H'(1)u\in\operatorname{im}H(1)$，取 $v$ 满足 $H(1)v=-H'(1)u$，便有 $H(z)(u+(z-1)v)=O((z-1)^2)$，与逆至多单极矛盾。

基点的 (2) 有解 $T_a=T_*,L=1$。把首行右端移到左侧，对未知量取导
$$
           \dot T_a-\sum_{n\ge1}A_n\dot T_{[a-n]}
                     -\sum_{n\ge1} j(a-n) A_n T_*\dot L .
$$
若为零，对 $a$ 平均，利用 $\frac1d\sum_a j(a-n)=-n/d$，再乘 $\Pi$，得 $\Pi H'(1)T_* \dot L=0$。所以 $\dot L=0$。对 $a$ 作有限 Fourier 变换，非零频率由 $H$ 在相应 $d$ 次单位根的可逆性消失。常数频率的解是 $T_* W$，$J_{\rm c}\dot T_0=0$ 又给 $W=0$。未知数与方程数相同，故由解析隐函数定理在固定邻域得到 $\mathcal A_a,\mathcal L$。

## 在商内取解

将[实际更新 (1)](era.md#更新)的时间点取 $v=a b_0$。按[任意整数折回 (3)](atlas.md#幂次和尾)，其所有 $C(v-n b_0),U(v-n b_0)$ 都可以还原到原周期，余项属于带任意小增长率的漂移理想。乘 $B^{3n}M_n(v)$ 后几何可和。因此
$$
           T_a^s=U(a b_0)R_s^{-1},\qquad
                 L^s=R_s(1+\partial_y f_s)R_s^{-1}
$$
在 $\mathcal I$ 的商里满足 (2)。实零次由[零次的物理校准 (2)](era.md#零次在实际表上的校准)趋于上述 $T_*,1$。未知量到 (2) 的残差和归一的局部逆在这一固定邻域全纯。把逆在残差零和实际残差间按线段积分，所有固定阶的系数均有共同上盖，故解的差仍属于 $\mathcal I$。得到 (1)，不需要在这个环上另行假定解析平坦性。

对中间的 $0\le v'\le b_0$ 或任一允许的额外外测 $O$，[移动更新 (1)](era.md#更新)的第二式可把 (2) 中的 $T_a,L$ 换为 $\mathcal A_a,\mathcal L$。具体地
$$
     U(a b_0+v')
        \equiv e^{3v'}\sum_{n\ge1} B^{3n}
              M_n^{v'}(a b_0)
              C_{[a-n]}^{-1}\mathcal A_{[a-n]}
                      \mathcal L^{j(a-n)} R_s
                                           \pmod{\mathcal I}.
                                                                    \tag{3}
$$
若外行是 $O$，改为 $M_n^O$ 且去掉 $e^{3v'}$。这就同时给所有互离紧族的一次插入在同一份柱方向上的解析表达。若实表确在一个固定的完全伸缩不动基场且用原磁表的全纯模板规则，$\mathcal L$ 的谱相应为低带 $e^{-\ell D}$ 的谱。上述结论本身只用整步，未把真实移动表在漂移商中的一个周期当作常数。
