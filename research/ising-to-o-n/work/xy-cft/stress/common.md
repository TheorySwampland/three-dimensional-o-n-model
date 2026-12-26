# 自由环的两层能否读出同一非平凡事件

**条件定理，研究推导待复核。** 取[内洞反向比较](outside.md)的全格距共形磁场、$B>0$、标准柱曲率和匹配单环。在这些条件下给出一个只需排除一个二值事件的补充检验。下述检验本身尚未证明。

半径用格步。固定充分大的整数 $K$，取
$$
         S=\partial Q_{\lfloor n/2\rfloor},\qquad V=\partial Q_n,\qquad
         I=Q_{\lfloor n/K\rfloor},\qquad D=Q_{4n}\setminus I .
$$
分别以 $p,q,\pi,Q$ 表全格、只切内盒 $I$、只切外盒 $Q_{4n}$、两盒都切后的自由态，在 $S,V$ 上取边缘。特别 $Q$ 是有限自由环 $D$。$K$ 只需使 $S$ 能用于[内洞的 (3)](outside.md)，并有 $K\ge128$。

**检验。** 不存在趋于无穷的 $n$ 子列及事件 $E_n=E_n(S)$、$F_n=F_n(V)$ 使
$$
        \liminf_n Q(E_n)(1-Q(E_n))>0,\qquad
                        Q(E_n\triangle F_n)\to0 .                   \tag{1}
$$
取某一个固定 $K$ 满足检验即够。只问完整原角，不测任何后验。特别若两层之间的最大相关在上极限严格小于一，则通过检验。还可把 $E_n,F_n$ 限定为下节给出的两个具体配分比的低水平集。

这一检验蕴含，对两种[一圈 $X=J,F_{12}$](fixed.md#两个测试) 分别有
$$
  \boxed{\qquad
         \text{真空反射取等 (R)}
              \quad\Longleftrightarrow\quad
                     L_X(n)\to L_X>0 .
  \qquad}                                                          \tag{2}
$$
$L_X(n)$ 只在[一对反足磁腿 (1)](meter.md)上测量。特别，无须另行控制一圈的自相关或壳预测。另有
$$
             m_n(X)=O_\epsilon(n^{-3+\epsilon})\quad(\epsilon>0)
                                                                    \tag{3}
$$
且仅从 $L_X(n)=O(1)$ 就能把 (3) 改成 $O(n^{-3})$。两种系数都趋于正常数时得到[固定模板的全部分离核和 Ward](gate.md)。

## 两个配分比

在原格定义
$$
          \alpha(S)=dp_S/dq_S,\qquad \gamma(V)=dp_V/d\pi_V .
$$
这两个正数都不超过常数。给定 $S$ 后切内盒不改外部核，给定 $V$ 后切外盒不改内部核。按[两切口配分比](../smoothing/collar.md#两次拆边的同点相乘)，在 $S,V$ 的联合记录上
$$
             d\pi=\chi\alpha\,dQ,\qquad dq=\chi\gamma\,dQ,\qquad
             dp=\chi\alpha\gamma\,dQ,\qquad 1\le\chi\le C .          \tag{4}
$$
可增读两层之间的任何自旋。取 $\chi$ 及两比值在 $Q$ 下联合收敛的任一子列，极限比值记为 $\alpha_*,\gamma_*$。

由[内切口的反向比较](outside.md)及[外切口的反向比较](../smoothing/box.md#定理)，分别有
$$
       \lim_{\epsilon\downarrow0}\limsup_n q(\alpha\le\epsilon)=0,
       \qquad
       \lim_{\epsilon\downarrow0}\limsup_n\pi(\gamma\le\epsilon)=0 .
$$
确实对应事件的 $p$ 概率分别至多 $\epsilon$。用 (4) 得
$$
           \{\alpha_*=0\}=\{\gamma_*=0\}\quad\text{几乎处处}.        \tag{5}
$$
例如 $\alpha\le\epsilon,\gamma>\delta$ 的 $Q$ 概率至多是 $q(\alpha\le\epsilon)/\delta$。又因 $\int\alpha\gamma\,dQ\ge C^{-1}$，(5) 中的共同事件概率小于一。若其为正，沿子列取充分慢趋零的共同连续阈值 $\epsilon_n$，则
$$
             E_n=\{\alpha\le\epsilon_n\},\qquad
             F_n=\{\gamma\le\epsilon_n\}
$$
就满足 (1)。因此在通过检验时
$$
                   \lim_{\epsilon\downarrow0}\limsup_n
                                Q(\alpha\gamma\le\epsilon)=0.        \tag{6}
$$
限定在上述具体阈值事件时，检验与 (6) 等价。因为 (6) 直接排除趋零阈值上的正质量。这就是双切环的完整中间记录相对于真态的一致绝对连续，反向已有有界密度。

## 从真空到自由盒

设 $Z_n$ 支撑半径为 $o(n)$，每个固定小比例的 $m_{\lfloor\lambda n\rfloor}(Z_n)$ 有界。假设对任意有限互离磁点词的配对在互离紧集上一致趋零。则
$$
                        m_n(Z_n)\to0.                               \tag{7}
$$
由[真空外壳 (2)](vacuum.md)，$P=E[Z_n\mid S]$ 有 $E_p |P|\to0$。在 $p$ 中先换成充分小比例 $\ell=\lfloor\lambda n\rfloor$ 的内核预测，再同时切出 $Q_{4\ell}$ 和 $I$。在 $\partial Q_\ell,S$ 两处的[删边支配](../../ising-ii/annulus/twist.md#任意记录与删边集合)给
$$
                    |\alpha P|\le C m_\ell(Z_n)\le C_\lambda .
$$
这里取 $4\ell<n/(4K)$。$P$ 也正是 $\pi$ 中的内核预测。因此
$$
         m_n(Z_n)\le E_\pi |P|
              \le \epsilon^{-1} E_p |P|
                      + C_\lambda Q(\gamma\le\epsilon).
$$
先送 $n$ 再送 $\epsilon$，由 (6) 得 (7)。

## 首次最大值

对 $0<p_0\le3$，若 $\sup_n n^{p_0}m_n(X)=\infty$，取趋于无穷的纪录位置 $n$，并记 $Z_n=X/m_n(X)$。则对固定 $0<r<1$，
$$
          \limsup_n m_{\lfloor rn\rfloor}(Z_n)\le r^{-p_0}.
$$
按[未知插入的分离核](visitor.md)及[径向能带](energy.md#一圈的立方型)取共同子列。在 $p_0<3$ 时所有磁配对为零。若 $p_0=3$ 且 $L_X(n)$ 有界，则[唯一自旋二](single.md)的系数是 $L_X(n)/(n^3 m_n(X))$ 连同固定负号，极限也是零。两种情形都由 (7) 与 $m_n(Z_n)=1$ 矛盾。这给出 (3) 及其所说的改进。

现在只设 $L_X(n)$ 有界。刚得到 $m_n(X)\le C n^{-3}$，故由[转移夹心](sandwich.md)或分离的双盒预测得到横轴六次幂上界。取[单枚定标](meter.md)及[真空外壳 (6)](vacuum.md)中的充分慢缩宽模板 $Y_n$，令
$$
                    Z_n=n^3 X+L_X(n)Y_n .
$$
其余项所有分离磁配对趋零，各固定小比例的预测有界。对任意固定小 $r>0$，以 $\lfloor rn\rfloor$ 为测量半径用 (7) 得 $m_{\lfloor rn\rfloor}(Z_n)\to0$。于是对两份相距 $n$ 的 $Z_n$ 切出互离的四倍盒即得
$$
           E[Z_n(0)Z_n(ne_3)]\to0,\qquad
           n^6 E[X(0)X(ne_3)]- C_T(A:A)L_X(n)^2\to0 .
$$
第二式由[反射平方展开](meter.md#反射平方还剩什么)得到，缩宽列可按该文的混合极限共同选取。代入该文 (4) 即得 (2) 的正反两向。

这里 (5) 排除了一侧密度消失、另一侧仍有正值的情形。两侧密度同时为零的正质量在论证中仍可能存在，正是 (1) 留作检验的内容。
