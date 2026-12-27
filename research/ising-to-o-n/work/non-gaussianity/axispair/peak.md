# 奇异末段要求两枚实际时间之间的磁响应上冲

**研究推导，待复核。** 采用[末图的任意方差探针](dual.md#末图任意有界方差窗)的全部假设及单位。三维最近邻零场三、四分量单位球面，偶周期磁化率端点的同温周期热力学极限，W、$3/2<\rho<2$ 宽二荷纪录、向外条件及有效尺度。任意弱端 $W$，$V_q(W,f)=1$。$I_t$ 是未除以 $s$ 的真实位置，实际时间除以 $m=s^3 b_s$。取 $K\Subset\{f>0\}$，以下每枚时间都限于 $sK$，且在终止以前。用 $q_t$ 表走到 $t$ 的图，$p$ 为全部走完的图，置
$$
   e=b_s/\sqrt{g_s},\qquad d=b_s/g_s,\qquad
   h_t=V_{q_t}(I_t,f),\qquad
   R(t,u)=\frac{V_{q_t}(I_t,I_u)}{e h_t}\qquad (t<u).
$$
真实停法 $\sigma$ 的报告选定 $D\subset sK$，未停或已结束时取空集，满足
$$
                 \int \frac1m\sum_{j\in D} B_j^p(f,f)\,d\nu\to0 .
$$

## 预报在以后每一枚位置的密度

在有限测度
$$
  d\Sigma=\mathbf1_{\{\sigma<t<u<v,\ I_v\in D\}}\,d\nu\,dt\,du\,dv
$$
下有
$$
         \boxed{\qquad R(t,u)\longrightarrow+\infty
                     \quad\text{依测度} .\qquad}                    \tag{1}
$$
这是在看到整段以前读出的二点。设 $\ell_t(i)=V_{q_t}(I_t,i)f_i/h_t$ 是真实终点的逐格条件概率，则
$$
          s^3\ell_t(I_u)=f(I_u/s)\,d\,R(t,u).
$$
故若 $d$ 有正底，每个固定 $L$ 都有
$$
    \Sigma\{I_u\notin A_t(L)\}\to0,\qquad
      A_t(L)=\{i\in sK:s^3\ell_t(i)>L\},\qquad |A_t(L)|\le s^3/L .
                                                                    \tag{2}
$$
筛选 $A_t$ 可以在 $t$ 时完成，完全不用知道 $D$。一般 $d$ 在上式把 $L$ 换成 $Ld$ 仍成立。此处依测度只断言有界部分的质量趋零，不除以 $\Sigma$ 的总质量。

证明时在 $t$ 的报告中，置
$$
                 C_t=\frac1m\sum_{j\in D} B_j^{q_t}(f,f)
$$
若 $\sigma\ge t$ 则取零。按 $\nu\,dt$ 限于 $sK$，有 $C_t\to0$ 依测度。确实用 $sK$ 内的时间作钟，固定一个钟点给出报告，由[逐格一访 (4)](../frame/column.md#回到弱桥前缀)，$C_t$ 与末图同量的条件平均之差趋零依概率。在 $\sigma<t$ 上选集已知，故该条件平均趋零。对任意有界钟区间积分后放开上界，由紧盒总时间高矩即可。

写 $x=I_t$，$Q=q_t$。留 $t$ 时的整份资料，再按原顺序走到 $i,j$ 两处，取 $j\in D$。用[固定图的两块比较 (5)](dual.md#只含真实核的三次式)，得
$$
 \begin{aligned}
 \mathbf1_{\{\sigma<t\}}
 \mathbb E_t\int_{t<u<v}\frac{\mathbf1_D(I_v)}{R(t,u)}\,du\,dv
 &\le \frac e{m^2}
      \sum_{i\in sK,j\in D} B_j^Q(i,f)\\
 &\lesssim_K C_t .
 \end{aligned}                                                      \tag{3}
$$
上式只在 $\sigma<t$ 使用。末行由 $f_i\gtrsim_K s^{-3}/\sqrt{g_s}$。若 $V_Q(x,i)=0$，该处未除之前的质量本已为零。按 $C_t\le\epsilon$ 与其补集拆开，前者用 (3)，后者对有界筛选用紧盒总时间高矩。这就证明 (1)。不需要对 $C_t$ 的大值先有矩界。

## 同一对位置在其余两幅图上的变化

写 $x=I_t,y=I_u$，先限 $|x_1-y_1|\ge\delta s$，$\delta>0$ 任给。由[弱桥末图的弦 (3)–(4)](chord.md#旧路后的一根弱桥)，在 $\nu\,dt\,du$ 下，$e/h_t$ 和 $V_p(x,y)/e^2$ 紧。乘上再一次时间仍紧，由紧盒时间高矩。故按 $\Sigma$，
$$
     \boxed{\qquad
        \frac{V_{q_t}(x,y)}{e^2}\to\infty,\qquad
        \frac{V_p(x,y)}{V_{q_t}(x,y)}\to0 .
      \qquad}                                                       \tag{4}
$$
若 $d$ 有正底，因 $V_q(x,y)\lesssim_\delta g_s$，还须
$V_q(x,y)/V_{q_t}(x,y)\to0$。也就是说在第一刀看到的二点同时远超初图和末图。若 $\delta$ 取向零，上述依测度结论在全体 $\Sigma$ 成立，因为[有序二访](../frame/restart.md#结论)给出等高位置质量为零。

在第二刀的图上可以保留一个归一。记 $C_2^Q(x,y)=\langle z_x^2\bar z_y^2\rangle_Q$。则
$$
   \int_{t<u,\ |x_1-y_1|\ge\delta s}
       \frac{V_{q_u}(x,y)}{h_u\sqrt{g_s}}\,d\nu\,dt\,du
      =\frac1{2m^2\sqrt{g_s}}
       \sum_{x,y\ {\rm 分离}}\int C_2^{q-T^\chi}(x,y)
                                          \,d\mu^q_{W,x}(\chi)
       \lesssim_{\delta,K} 1 .                                      \tag{5}
$$
因为 $h_u$ 恰约去末段，$x\to y$ 的真实中段在其余表再加一条同端桥，给出二荷的一半。对 $W\to x$ 用[两块格条件](../saturation/weak/passive.md#一份正实部不等式)提出 $V_q(W,x)$，余下 $C_2^q(x,y)\lesssim_\delta b_s^2$。$\sum_{x\in sK}V_q(W,x)\lesssim_K s^3\sqrt{g_s}$。故
$$
 \frac{e^2}{h_u\sqrt{g_s}}\frac{V_{q_u}(x,y)}{V_{q_t}(x,y)}\to0
                      \qquad\text{依 }\Sigma\text{ 测度}.
$$
这里仍保留了 $h_u$，未得到两刀之间必已耗去全部上冲。

可同时取固定有限多枚在 $\sigma$ 和 $v$ 之间的时间，在每对先后位置上使用 (1)–(4)，只需由总时间高矩放开其余各枚。若能排除这些上冲，就能令 $\Sigma$ 的质量趋零，从而由三枚时间都落在 $D$ 的部分排除[整个奇异末段](../duplicate/lastclock.md#结论)。
