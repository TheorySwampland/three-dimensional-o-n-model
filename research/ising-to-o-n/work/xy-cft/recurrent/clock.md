# 双副本开迹两次占据的精确缺损

**有限图推导，待复核。** 取[有向核](reciprocity.md)的 $p=1,P=0$，记初始核为 $G$。在 $a\to b$ 的双副本开迹上令 $T_i$ 为已在 $i$ 用掉的时间，$t_i=1-T_i$。记
$$
       M_{ab}(i,x)=\int T_i T_x\,d\mu_{ab},\qquad
       H_{xi;ab}=\langle z_x z_i\bar z_a\bar z_b\rangle,\qquad
       W_{xi;ab}=G_{xa}G_{ib}+G_{xb}G_{ia}-H_{xi;ab}.
$$
允许外端混合为任意实窗。以下积分中的 $K'$ 为按实际时间删去给定开迹、带上余图电荷后的有向二点，$D=G-K'$。

## 对称部分

任意实窗 $f$ 都有
$$
 \boxed{\begin{aligned}
   2 M_{ff}(i,x)
      &=G_{if}G_{ix}G_{xf}-\int D_{if}D_{fi}\,d\mu_{xx}\\
      &=G_{if}G_{ix}G_{xf}-\int D_{ix}D_{xi}\,d\mu_{ff} ,\\
   4 M_{ff}(i,x)
      &=G_{ix}H_{xi;ff}+\tfrac13 H_{ii;xf}^2
          +\int\frac{(K'_{if}-K'_{fi})^2}{t_i}\,d\mu_{xx} .
 \end{aligned}}                                                      \tag{1}
$$
其中 $i=x$ 也成立。特别地，
$$
 \boxed{\quad
      |4 M_{ff}(i,x)-2G_{if}G_{ix}G_{xf}|\le G_{ix} W_{xi;ff}.
        \quad}                                                       \tag{2}
$$

先在 $x$ 以单位速率系数删根闭迹。对位置 $i$ 的一次时间公式用[时间衰减 (2)–(3)](../separated/erasure.md#有向二点核的微分)，读到时刻 $s$ 得
$$
         E[K_{fi}(s)K_{if}(s)]
           =2\int T_i e^{-s T_x}\,d\mu_{ff}.
$$
在零时刻求导有
$$
          2M_{ff}(i,x)=G_{if}^2-\int K'_{if}K'_{fi}\,d\mu_{xx}.
$$
此步也可只展开一次跳跃。读数的条件期望受起始读数的绝对值上盖控制，因在任意现态、非负窗上再删圈只对一次时间乘 $e^{-sT_x}$。零背景单位振幅时 $\mu_{xx}$ 是概率，故可对第一次跳后求有界收敛，实窗用正负部。按[行均值 (1)](../separated/terminal.md#精确均值和平方)有
$$
       \int D_{if}\,d\mu_{xx}=\int D_{fi}\,d\mu_{xx}
                                       =\tfrac12 G_{ix}G_{xf}.
$$
展开乘积即得 (1) 第一行；第二行是[互易式](reciprocity.md#交换)，(2) 也由该文 (5) 得到。

最后，$\mu_{xx}$ 下 $(K'_{if},K'_{fi})$ 的联合律关于互换对称。以 $U,V$ 分别记这两个量。由[行平方公式](../separated/terminal.md#精确均值和平方)，
$$
 \begin{aligned}
     \tfrac12 G_{ix}W_{xi;ff}-\int D_{if}D_{fi}\,d\mu_{xx}
       &=\tfrac12\int\left[(U-V)^2+
                        \frac{T_i}{t_i}(U^2+V^2)\right]d\mu_{xx}\\
       &=\tfrac12\int (U-V)^2/t_i\,d\mu_{xx}
                   +\int(T_i/t_i)UV\,d\mu_{xx}.
 \end{aligned}
$$
最后一项由[已访点的混合矩 (1)](palm.md#一个精确积分)为
$H_{ii;xf}^2\int_0^1 l(1-l)\,dl=H_{ii;xf}^2/6$。允许用非有界的 $l/(1-l)$，先在非负标签上截断再按实窗展开。代回即得 (1) 最后一行。

## 允许看过标记位置再选外窗

给定有限顶点集 $E$，$n=|E|$，测试窗都支在 $E$ 上。置
$$
   X=\max_{a\in E}\sum_{b\in E}G_{ab},\qquad
   \Delta=\frac1{n^2X^2}\sum_{a,b,i,x\in E} W_{ix;ab},\qquad
   h(L)=\frac1{nX}\sum_{i,x\in E} G_{ix}
                         \mathbf1_{\{G_{ix}>L X/n\}} .
$$
由[开迹的实际次序](../separated/chronology.md#两个次序的差)定义 $I_{ab}(i,x)$，只计先读到 $i$ 再读到 $x$ 的两枚时间标记。则对 $L>0$，
$$
   \boxed{\quad
    \frac1{n X^3}\sum_{i,x\in E}\,
     \sup_{|f|,|g|\le1}
        \left|4 I_{fg}(i,x)-G_{fi}G_{ix}G_{xg}\right|
                    \le C\big(L\Delta+h(L)\big) .
       \quad}                                                       \tag{3}
$$
两个窗可对每一对位置独立选取，不要求 $f,g$ 同号或非负。

事实上 $I_{ab}(i,x)+I_{ab}(x,i)=M_{ab}(i,x)$，后者关于 $a,b$ 对称。由 (2) 极化，注意 $W$ 逐项非负，
$$
   |4 M_{fg}(i,x)-G_{ix}(G_{if}G_{xg}+G_{ig}G_{xf})|
                         \le 2G_{ix}\sum_{a,b\in E} W_{xi;ab}.
$$
再由该文 (1)，有序差乘四后与
$G_{ix}(G_{fi}G_{xg}-G_{fx}G_{ig})$ 的差至多
$$
                G_{ix}\sum_{a,b\in E}(W_{ax;bi}+W_{ai;bx}) .
$$
在 $G_{ix}\le L X/n$ 的部分可直接求和。其余部分在对称式用 $W_{xi;ab}\le G_{xa}G_{ib}+G_{xb}G_{ia}$，总费用至多 $C nX^3 h(L)$。在有序差式不能同样对 $W_{ax;bi}$ 放宽，因为会多出 $G_{ix}^2$。此处直接用实际时间非负，
$$
    |I_{fg}(i,x)|\le M_{\mathbf1_E\mathbf1_E}(i,x)
                                \le G_{ix}X^2
$$
即可，最后一步仍用 (2)。这证明 (3)。

在三维自由临界方盒，若普通二点具有 $X_s/X_R\lesssim(s/R)^\sigma$ 于全部 $1\le s\le R$，$0<\sigma<3$，且 $\Delta$ 趋零，(3) 右边可取 $C\Delta^{\sigma/3}$。确实 $G_{ix}\lesssim (X/n)(R/(1+|i-x|))^{3-\sigma}$，故 $h(L)\lesssim L^{-\sigma/(3-\sigma)}$，取 $L=\Delta^{-(3-\sigma)/3}$ 即得。没有假定此处的二点平方一致可积。
