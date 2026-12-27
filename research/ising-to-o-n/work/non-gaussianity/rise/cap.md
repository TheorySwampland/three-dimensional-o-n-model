# 双臂真实终点在一访单位下一致可积

**研究推导，待复核。** 取[按标记集合的高矩](subset.md#结论)的条件和单位。三维最近邻零场四分量模型，在偶周期磁化率端点先取该温度周期热力学极限，假设 W，取共同纪录、严格向外幂及有效图。非负弱腿 $U,P$ 可任取。直连桥的一访 $A_E=\int L_E\,d\mu$，$A=A_D$，同窗双臂 $\Pi$ 质量为 $M$。记
$$
     M_E=\tfrac12\langle z_U z_P\bar z_F\bar z_{F\mathbf1_E}\rangle_q ,
     \qquad F=\mathbf1_D/(s^3\sqrt{g_s}) .
$$
即在两条臂中等概率挑一条，保留其终点在 $E$ 的质量。

## 局部不等式

任给 $\epsilon>0$，在充分晚的有效图上，对任意 $E\subset D$ 有
$$
 \boxed{\quad
      M_E\le \epsilon A_E+
           C_\epsilon \int(L_E^1+L_E^2)d\Pi
          \le \epsilon A_E+
           C_{\epsilon,k} M^{1-1/k}
                         [\ell(E)(M+A_E)]^{1/k}.
        \quad}                                                      \tag{1}
$$
$k$ 取[子集高矩](subset.md#结论)中的任一充分大奇数，第二式就是其 (2)。由[同窗定价 (1)](price.md#结论)有 $M\lesssim A$。因此
$$
       \ell(E)\to0,\quad A_E=O(M)
                     \quad\Longrightarrow\quad M_E=o(M).
$$
一般情形 $A>0$ 时，总有 $M_E=o(A)$ 对 $\ell(E)\to0$ 成立。

### 一枚随格点选的近窗

写 $V$ 为当前图的实际二点，$g=g_s,\ b=b_s$。在盒内每一处 $i$ 取非负磁窗 $f=f_i$，支在 $D$ 内，位置距 $i$ 至多 $rs$，格点系数至多 $C r^{-3}F$，总权为 $1/\sqrt g$。这里 $r$ 先取小正数，再在有效图上取极限。按[分离角词及体积窗](../frame/chamber.md#结论)，记 $p_i=V(f,i)/\sqrt g$，有
$$
      V(f,F)\lesssim1,\quad
      C(2f-2i)\gtrsim b\,p_i^2,\qquad
         \lim_{r\downarrow0}\liminf_s\inf_{i\in D} p_i=\infty .
$$
$C$ 是平面磁表。确实第一式用 $F$ 的普通行和以 $\sqrt g$ 为单位一致有界。后两式先取任意共同子列，在每个固定 $r$ 上，$p_i$ 是[正质量混合](../tensor/apply.md#结论)在小窗上的平均加一致小量；径向核在零点发散。二荷式以 $b$ 为单位是 $\sqrt2\,p_i^2$ 加一致小量。格盒边缘也可在内侧取小窗。统一性的逻辑可用反例列，即先让 (1) 中 $C_\epsilon$ 趋无穷，沿该列选有上述极限的子列，再固定一个 $r$。

在 $U+P-i-F$ 与 $2f-2i$ 上作[一枚共同负腿的交换](price.md#一枚共同负腿)，得到
$$
 \begin{aligned}
   C(U+P-i-F) C(2f-2i)\lesssim{}&
           C(U+P+f-F-2i)V(f,i)\\
          &+C(U+P-2i) C(2f-i-F).
 \end{aligned}
$$
其中 $C(2f-i-F)\le 2 V(f,i)V(f,F)$。再用实际配法，
$$
       C(U+P+f-F-2i)
           \le C(U+P-2i)V(f,F)
                         + C r^{-3}\int (T_i^1+T_i^2)\,d\Pi .
$$
这里**只在末项**把 $f$ 放大成 $C r^{-3}F$。若 $+f$ 接 $-F$，可用[指定普通配对](../larger/ordinary.md#背景与普通响应)把这一对整体取出，费用就是 $V(f,F)$。若接 $-i$，则可改成 $F$ 再按两臂切口求和。于是
$$
       \frac{C(U+P-i-F)}{\sqrt g}
         \lesssim\frac1{p_i}
             \left[\frac{C(U+P-2i)}b+
                 \frac{r^{-3}}b\int (T_i^1+T_i^2)\,d\Pi\right] .
$$
先令第一项的系数充分小，在 $E$ 按 $d\ell$ 积分，得到 (1)。

## 同时正时间

设 $M\ge c_0 A>0$，$c_0$ 固定。则有仅依赖固定参数的 $c>0$，使
$$
 \boxed{\begin{aligned}
      \ell\{i\in D:\langle z_U z_P\bar z_i^2\rangle_q\ge c b M\}
                                 &\ge c,\\
             \Pi\{L_D^1\ge c,\ L_D^2\ge c\}&\ge c M .
 \end{aligned}}                                                     \tag{2}
$$
首式若不成立，取反例列使该相对一访在格胞测度下趋零。由[真实终点分解](singular.md#两臂中的一枚)，有 $\ell(S)\to0$ 而 $M_S/M\to1/2$，与 (1) 矛盾。次式若不成立，则由[双臂高矩](price.md#结论)的一致可积性，沿反例列 $\int L_D^1L_D^2d\Pi=o(M)$。由[集中判据](concentration.md#结论)及 $M\asymp A$ 与首式矛盾。这也说明，无论比值如何，若两臂没有同时正时间，即对每个固定 $c>0$ 事件质量均为 $o(M)$，则 $M=o(A)$。

(2) 保留两臂的真实接合份额。单独把两臂各按自身磁质量定标，不一定看得见这份正质量。此处未推出 $A\lesssim M$，也未将双臂上的两次时间换成同一条直连桥的两次时间。
