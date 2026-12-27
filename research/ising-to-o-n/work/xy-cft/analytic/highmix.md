# 正的驻定字母律上，任意内外事件的相对乘积估计

**研究推导，待复核。** 取[可升高的磁截止](highcut.md)及其 $P_t,\gamma_o,\gamma_e$。令 $0<r<R$，$s=R/r$。$U,V$ 分别是内球 $B_r$ 和外部 $B_R^c$ 的读数，取值在 $[0,1]$。两端可各加相互独立的私人随机数。写 $P=P_t$。

## 任意指定的加性幂

取 $0<\gamma<\gamma_o$。若任一端在共同反号下不变，还可取 $1<\gamma<\gamma_e$。任给 $M>0$，在一只依赖 $M,\gamma$ 的共同小实球上，
$$
 \boxed{\quad
   |P(UV)-P(U)P(V)|
       \le C_M s^{-\gamma} P(U)P(V)
             + C_M s^{-M}\sqrt{P(U)P(V)} .
       \quad}                                                       \tag{1}
$$
可取 $s\ge2$，常数与两端支撑内的位置数无关。特别给 $d\downarrow0$，任取 $\epsilon,A>0$，$s\ge d^{-\epsilon}$ 时末项可换为 $d^A$。这一用法所选的截止和参数球**不随** $d$ 变化。

先平均掉私有数。若用反号偶，给另一端再取偶部，等式与各个均值不变。取 $0<\theta<1/4$ 使 $(1-2\theta)\gamma_*>\gamma$，$\gamma_*$ 表所用的 $\gamma_o$ 或 $\gamma_e$。在[任意高度的投影](highcut.md#磁概率空间的实际谱)中取 $H>M/\theta+4$，以 $E$ 表 $T$ 在 $(B^{-d_{\rm circ}},1]$ 的投影。$T$ 是该处的离散缩放一步。令 $n=\lfloor\log_B s\rfloor-1$，只需证明 $n$ 充分大的情形。在 $2\le s\le s_0$ 用 Cauchy 增大 $C_M$ 即可。

将内球作为半径 $\sqrt B r$ 的开球内读数，外端相对于半径 $B^n\sqrt B r$ 的球作反演，再换到内端的单位。两端均严格在各自的单位球内，向量记为 $u,v$。令 $a=P(U),b'=P(V)$，则 $\|u\|\le\sqrt a,\ \|v\|\le\sqrt{b'}$，且
$$
       P(UV)-ab'
          =\langle (1-\Pi_{\rm vac})v,T^n(1-\Pi_{\rm vac})u\rangle .
$$
球外可先读取任意有限支撑的柱，再用同一上界作二阶极限。

置 $m=\lfloor\theta n\rfloor$。由有限带的有界测试基，对于其中任意一枚 $f$，
$$
 \big|\langle [f],T^m u\rangle\big|\le\|f\|_\infty a,\qquad
     \big|\langle [f],(1-E)T^m u\rangle\big|
                                \le C B^{-m d_{\rm circ}}\sqrt a .
$$
第一式是未作谱投影的实际配置期望，因 $U$ 非负、伸缩不改其均值。第二式只用 Hilbert 范数。故
$$
     \|T^m u\|\le C_M(a+B^{-m d_{\rm circ}}\sqrt a),\qquad
     \|T^m v\|\le C_M(b'+B^{-m d_{\rm circ}}\sqrt{b'}).
$$
用 (2) 的非真空收缩于中间的 $n-2m$ 步，再用 $a,b'\le1$，即得 (1)。从始至终只需在 Hilbert 空间中作**单次**内外配对。无需对多个小球向同一大球的乘法算子给界。

## 字母、整批和相对预测

式 (1) 也适用于[正驻定字母律](../realization/letter.md)的任意两端事件。距离改为两端所用格胞的实际支撑距离。可同时包含由共同 $K$ 生成的父位、预先给定的任意补读档及局部私有历史，只要两套实际输入支撑分别留在两端。在有限个位置上先从完整子树的底层生成字母，再由[有限步读取](../realization/letter.md#在任意有限盒上)以相同的磁律及局部核实现底层的逼近。常数不依赖所选的树深，故传极限即可。可数表用条件期望逼近。若用偶指数，只需积分完本端私有数后有反号对称。

有三种直接推论。

* 若给定正数 $\epsilon,A$ 和整数 $k$，$U_1,\ldots,U_k$ 各支在小球，每一球距其余实际支撑至少为自己半径的 $d^{-\epsilon}$ 倍，则
$$
       \left|P\left(\prod_i U_i\right)-\prod_i P(U_i)\right|
            \le C_k d^{\epsilon\gamma}\prod_i P(U_i)+d^A .
$$
    每次把一球与其余乘积配对即可，$M$ 选大。相应的一侧乘积上盖也可用在 $k\le d^{-C}$ 时，前因子换成 $(1+C_M d^{\epsilon\gamma})^k$，余项亦乘相同前因子并预留 $k$ 倍。当 $k d^{\epsilon\gamma}$ 不小时，这一前因子未必接近一。

* 对一个内端事件 $U$，给出全部外部 $\mathcal G$，除 $P$ 质量 $d^A$ 外，
$$
       \big|P(U\mid\mathcal G)-P(U)\big|
                      \le C d^{\epsilon\gamma}P(U)+d^A .
$$
    确实在 (1) 取相应正、负异常事件为 $V$，末项先取到 $d^{2A+2}$。所以任意多项式个预定检验可共用同一好集。对自适应选择者，只有所有可能用到的检验也在这张名单里时才能直接取并。

* 若 $\mathcal G$ 只读外部，$Z$ 是内端支在半宽 $r$ 盒上的 $[0,1]$ 值事件，(1) 可写作
$$
   \left\|\left(|P(Z\mid\mathcal G)-P(Z)|-C_M s^{-\gamma}P(Z)\right)_+
                         \right\|_{L^1(P)}
                         \le C'_M s^{-M}\sqrt{P(Z)} .
$$
    取正负各自超过门槛的事件即可。这里仍只给定一个内端测试，没有逐原子求和后声称两端联合密度的相对上盖。
