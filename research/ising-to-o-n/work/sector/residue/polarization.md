# 双匹配路径的残余核极化

本文只用有限二分图的非负边权和完美匹配的两色换路。克隆指标一直保留到匹配计数完成。外腿可以非负加权。取同一非负权 $f$ 时，假设正、负点有固定同标，正负权都取 $f$。不要求删路后仍交换对称。

## 记号

设 $Z>0$ 为完美匹配配分函数，$F_{a_1\dots a_r;b_1\dots b_r}$ 为删去所列正、负点后的配分函数除以 $Z$。同一侧标签重合则定义为零。记 $G_{ab}=F_{a;b}$ 和

$$
J(ai;jk)=\frac{G_{aj}G_{ik}+G_{ak}G_{ij}-F_{ai;jk}}2.
$$

$\mu_{ab}$ 来自红洞 $a^+,b^-$ 和蓝完美的叠加。删去其唯一开路 $\gamma$ 后，剩余两套完美匹配，故路径质量是 $w(\gamma)Z(H\setminus\gamma)^2/Z^2$，总质量 $G_{ab}$。在删路图上定义同样的 $G^\gamma$，遇已删端点取零，写 $D_{ij}=G_{ij}-G^\gamma_{ij}$。已知的一阶式为

$$
\int D_{ij}\,d\mu_{ab}=J(ai;bj).
$$

**稀疏图的约定。** 为免除以零，正文先对所有边权严格为正的完全二分图写出。推广到非负边权时，所有二阶式将 $\int D_{ij}D_{k\ell}\,d\mu_{ab}$ 解释为

$$
\sum_{\gamma:a\to b}\frac{w(\gamma)}{Z^2}
\big[ Z(H\setminus\gamma)G_{ij}- Z((H\setminus\gamma)\setminus\{i^+,j^-\})\big]
\big[ Z(H\setminus\gamma)G_{k\ell}- Z((H\setminus\gamma)\setminus\{k^+,\ell^-\})\big].
$$

删去同一端点两次的配分函数取零。二阶 $G^\gamma$ 式也用相同的去分母约定。这样所有等式与不等式由有限和连续延拓得到，保留了 $Z(H\setminus\gamma)=0$ 而删洞后有完美匹配的贡献。若只在原概率支持上计算二阶平方和，其值至多为这个延拓值，故 (4) 仍成立。

分解时若两色同号洞重合，保留一条零长的异色连线。出现两条红色同号重合洞时原乘积按定义为零，若这些点分属已删路径和余图，余图读数也为零。

## 同行极化

固定正点 $a,i$ 和负点 $b,j,k$，则

$$
\boxed{\int D_{ij}D_{ik}\,d\mu_{ab}=G_{ib}J(ai;jk).}
\tag{1}
$$

交换正负类得到同列公式。证明令

$$
Y_{b;jk}=\int G^\gamma_{ij}G^\gamma_{ik}\,d\mu_{ab}.
$$

叠加红洞 $a^+,i^+,b^-,j^-$，蓝洞 $i^+,k^-$。$i^+$ 已被两色删去，余下的 $a^+$ 必接 $b^-$ 或 $j^-$，因为异色开路端点同号。按所接负点分解，移去红红开路，得

$$
Y_{b;jk}+Y_{j;bk}=G_{ik}F_{ai;bj}.
$$

此等式在 $a=i$ 或 $b=j$ 时两端为零，在 $k=b$ 或 $k=j$ 时只有一个可行配对，仍成立。循环三式解得

$$
2Y_{b;jk}=G_{ik}F_{ai;bj}+G_{ij}F_{ai;bk}-G_{ib}F_{ai;jk}.
$$

展开 $D$ 并用一阶式即得 (1)。在 $j=k$ 时复原 $\int D_{ij}^2\,d\mu_{ab}=G_{ib}G_{aj}G_{ij}$。若有 $G_{ib}>0$，则 $J(ai;\cdot,\cdot)$ 是半正定核。若 $G_{ib}=0$ 对所有 $b$ 成立，非负双匹配交换给出 $0\le F_{ai;jk}\le G_{aj}G_{ik}+G_{ak}G_{ij}=0$，结论仍成立。

这个结论对固定的两个不同正点也有效。将两个正点分别非负求和不会破坏半正定性。故 $J(fg;v,v)\ge0$ 对任意非负 $f,g$ 和任意实 $v$ 成立。它不要求 $J$ 在完整的对称二次张量空间半正定。

## 全窗恒等式

记 $V=G_{ff}$、$F_4=F_{ff;ff}$、$F_6=F_{fff;fff}$ 和 $J_f=V^2-F_4/2$。对 $\mu_{ff}$ 也按外腿 $f$ 非负求和。则

$$
4\int (G^\gamma_{ff})^2\,d\mu_{ff}=V F_4+\tfrac13 F_6.
\tag{2}
$$

证明叠加红两正两负洞，蓝一正一负洞，六条外腿均以 $f$ 加权。红正到红负的开路条数 $m$ 只能为一或二。若蓝正与蓝负各自接红同号洞，则 $m=1$。若蓝正与蓝负直连，则 $m=2$。左侧按四种红正红负标签组合移去一条直连路，恰好是 $m$ 的总权。原质量是 $V F_4$。再计一次 $m=2$ 的配置时，翻转蓝正蓝负之间的开路线色就得到红六洞和蓝完美，附加限制为指定正点与指定负点直接相连。所有六条腿使用相同的权，此限制取总量的 $1/3$。此换色不改变任何边的总次数，且可逆。

以 $\int G^\gamma_{ff}d\mu_{ff}=F_4/2$ 展开得

$$
\boxed{\int D_{ff}^2\,d\mu_{ff}=V^3-\tfrac34VF_4+F_6/12.}
\tag{3}
$$

在红六洞、蓝完美中，把指定正点所接的三种负伙伴之一的开路换色，去掉换色后必须仍直连的限制得 $F_6\le 3V F_4$。故

$$
\int D_{ff}^2\,d\mu_{ff}\le V J_f.
\tag{4}
$$

式 (1) 和 (3) 各有用途。前者能直接控制固定一端的任意有符号读数。后者表明若归一化四点缺损消失，则沿开路删点后正测试窗的二点函数在二阶均值中稳定。其方差小这一事实本身尚不能将局部硬约束提升到同尺度四点缺损。

## 双窗极化与长度约束

现要求两侧同标且边权矩阵 $W$ 对称。给定另一非负测试 $h$，用 $\langle A,B\rangle_{ab}$ 表示沿 $\mu_{ab}$ 的二阶积分，包含前文的去分母延拓。先在有限克隆图上对边权作 $W\mapsto W+t hh^\mathsf{T}$ 扰动，右导数取在 $t=0$。当 $h=e_x$ 为单个克隆时有

$$
\boxed{2\langle D_{ff},D_{hh}\rangle_{ff}
=\|D_{ff}\|_{hh}^2 +\|D_{fh}-D_{hf}\|_{ff}^2
-\tfrac12\partial_t J_f.}
\tag{5}
$$

**计数证明。** 记 $g=G_{hh}$、$u=G_{fh}$、$j=J(fh;ff)$、$r=J(fh;fh)$、$P=F_{ffh;ffh}$。取三正三负洞全为红的叠加，蓝为完美匹配，双方各有一条外腿权 $h$，其余外腿权 $f$。指定的两条 $h$ 腿没有相连的质量记为 $Q$。令

$$
A=\langle G^\gamma_{ff},G^\gamma_{hh}\rangle_{ff},\quad
B=\langle G^\gamma_{fh},G^\gamma_{hf}\rangle_{ff},\quad
C=\langle G^\gamma_{ff},G^\gamma_{hf}\rangle_{fh},\quad
E=\|G^\gamma_{ff}\|_{hh}^2.
$$

用 (2) 中红异号直连数 $m$ 计数，有

$$
\begin{aligned}
4A&=gF_4+P-Q,\\
2B+2C&=uF_{ff;fh}+Q/2,\\
A+2C+E&=VF_{fh;fh}+P/2-Q/4 .
\end{aligned}
\tag{6}
$$

第一式取蓝洞 $h,h$。第二式取蓝洞 $h,f$，红洞 $ff;fh$。额外直连的质量是全红六洞中正 $h$ 接到指定负 $f$ 的质量，恰为 $Q/2$。第三式取蓝洞 $f,f$，红洞 $fh;fh$。额外直连的质量等于指定正 $f$ 接指定负 $f$ 的质量。当两条 $h$ 相连时占 $1/2$，不相连时占 $1/4$。这给出 $(P-Q)/2+Q/4$。交换正负侧后所得的数量相同，故两项都用 $C$。

记 $A_0,B_0,C_0,E_0$ 为将 $A,B,C,E$ 中的 $G^\gamma$ 换成 $D$ 的结果。用一阶式得

$$
\begin{aligned}
A&=A_0+gV^2-Vr-gJ_f,\qquad &B&=B_0+Vu^2-2uj,\\
C&=C_0+Vu^2-uj-Vr, &E&=E_0+gV^2-2Vr.
\end{aligned}
$$

代回 (6) 消去 $Q$，得到

$$
A_0+B_0=uj+E_0/2+(P-gF_4)/8+Vr-Vu^2/2 .
$$

逐边求导给 $\partial_t V=F_{fh;fh}-Vg=u^2-2r$，$\partial_t F_4=P-gF_4$，故最后三项之和为 $-\partial_t J_f/4$。

这里还要注意 $h$ 不是单个克隆时不能把 (1) 对同一端随意极化。令

$$
M_h=\|D_{hf}\|_{ff}^2=\|D_{fh}\|_{ff}^2 .
$$

单个克隆 $h=e_x$ 时才由 (1) 直接得 $M_h=uj$。一般 $M_h\le uj$，见下文。因此 (5) 的一般形式精确为

$$
\boxed{2\langle D_{ff},D_{hh}\rangle_{ff}
=\|D_{ff}\|_{hh}^2 +\|D_{fh}-D_{hf}\|_{ff}^2
+2(uj-M_h)-\tfrac12\partial_t J_f.}
\tag{7}
$$

为证 $M_h\le uj$，对每个克隆 $i$ 记 $u_i=G_{if}$、$j_i=J(if;ff)$。由 (1) 与三角不等式，

$$
\|D_{hf}\|_{ff}\le\sum_i h_i\sqrt{u_i j_i}
\le\sqrt{\big(\sum_i h_i u_i\big)\big(\sum_i h_i j_i\big)}.
$$

**XY 单点推论。** 取 $h$ 为一个原格点的所有克隆之和，先取有限克隆再趋于全克隆。此时 $g\to1$，$F_{fh;fh}\to V$，$P\to F_4$，因为插入 $|z_x|^2=1$。因此 $\partial_t J_f\to0$。由 (7) 和一阶式，

$$
\liminf \langle D_{ff},D_{hh}\rangle_{ff}
\ \ge\ \tfrac12\liminf\|D_{ff}\|_{hh}^2
\ \ge\ \tfrac18 G_{fx}^4 .
\tag{8}
$$

这里的最后一步使用 $\|D_{ff}\|^2_{hh}\ge J(fh;fh)^2/g$ 和 $J(fh;fh)\to G_{fx}^2/2$。式 (8) 给出了一个混合残差非负性。它并未给出跨所有尺度的单泡下界。
