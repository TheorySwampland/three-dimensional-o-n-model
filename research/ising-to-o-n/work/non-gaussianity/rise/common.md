# 在一张报告图上同时读取余段各对二点

**研究推导，待复核。** 取[两时刻上冲](../axispair/peak.md#预报在以后每一枚位置的密度)的三维最近邻三四分量、偶周期磁化率端点同温周期热力学极限、W、宽二荷纪录、向外条件及有效尺度。沿用其弱桥 $\nu$、格点位置 $I_t$、普通终窗 $f$、内紧盒 $K\Subset\{f>0\}$，时间已经除以 $m=s^3 b_s$，$e=b_s/\sqrt{g_s}$。位置限于 $sK$，但两次读取之间可离开。$\sigma$ 是任意真实报告，$Q=q_\sigma$ 是此时的图。$D\subset sK$ 由报告选定，若未触发或已经结束则取空，$p$ 是末图。设
$$
     \int d\nu\,\frac1m\sum_{j\in D}B_j^p(f,f)\to0,
      \qquad B_j^p(a,b)=\tfrac12\langle z_j^2\bar z_a\bar z_b\rangle_p .
$$

## 结论

在测度 $\mathbf1_{\{\sigma<t<u<v,\ I_v\in D\}}d\nu\,dt\,du\,dv$ 下，
$$
        \boxed{\qquad
        e^{-2} V_{Q}(I_t,I_u)\longrightarrow+\infty
                         \quad\text{依测度} .
           \qquad}                                                \tag{1}
$$
这里用**同一张**真实报告图，包括 $t$ 前尚未读的部分。没有按 $D$ 的占时再归一化。最后一枚以前可取任意固定数目的时间，对每一对同时成立。也可以用末图只加回两刀之间的原始时间，见 (4)。

### 先留住报告

若报告时仍然存活，写 $a$ 为活动腿，$h=V_Q(a,f)>0$。以下条件界只要有限图，三、四分量，任意非负 $a$。记 $C_D(Q)=m^{-1}\sum_{j\in D}B_j^Q(f,f)$，则
$$
  \begin{aligned}
   \mathbb E_\sigma\int_{\sigma<t<u<v}
               \frac{e^2\mathbf1_D(I_v)}{V_Q(I_t,I_u)}\,dt\,du\,dv
       &\lesssim_K C_D(Q),\\
   \mathbb E_\sigma\int_{\sigma<t<v}
            \frac{h e\mathbf1_D(I_v)}{V_Q(a,I_t)}\,dt\,dv
       &\lesssim_K C_D(Q).
  \end{aligned}                                                     \tag{2}
$$
零分母处本无时间质量。第二式直接用[两块比较 (5)](../axispair/dual.md#只含真实核的三次式)。为证第一式，在 $x=I_t,y=I_u,j=I_v$ 处切开余桥。未归一的四段 $a\to x,x\to y,y\to j,j\to f$ 使用同一余量。先积第二段，把其余三段放入同一平面的荷表，按[共表染色](../traceaxis/color.md#一份公共的底层测度)只给指定配法，再放开配法。得到上界
$$
   \begin{aligned}
   &\int d\mu^Q_{x,y}(\gamma)\,
                  \langle z_a z_j^2\bar z_x\bar z_y\bar z_f
                                                   \rangle_{Q-T^\gamma}\\
   &\hspace{15mm}\le V_Q(x,y)
                  \langle z_a z_j^2\bar z_x\bar z_y\bar z_f\rangle_Q .
   \end{aligned}
$$
末行是[两块格条件](../saturation/weak/passive.md#一份正实部不等式)，第二段用补块的一根实轴。约掉 $V_Q(x,y)$ 后，将 $x,y$ 各自依 $\sum_{sK}\delta_x\le C_K(m/e) f$ 放大。按[共同负窗 (2)](../traceaxis/exchange.md#全部负腿取真实终点窗)，
$$
        \langle z_a z_j^2\bar z_f^3\rangle_Q
                           \le 6 h B_j^Q(f,f) .
$$
乘 $e^2/(hm^3)$ 即得 (2)。

由[普通一访的报告比较 (4)](../frame/column.md#回到弱桥前缀)，$C_D(Q)\to0$ 依概率。按 $C_D(Q)\le\epsilon$ 与其补集拆开。前者用 (2)，后者用[弱桥紧盒总时间高矩](../frame/restart.md#多添普通桥)，即得 (1)。多枚时间在总时间有界处直接放开其余各枚，仍以同一高矩撤去截断。

特别当 $b_s/g_s$ 有正底，给定报告即可画出一张图
$$
   \mathcal E_Q(L)=\{(x,y)\in (sK)^2: V_Q(x,y)>L g_s\}.
$$
其边密度至多 $C_K V_Q(f,f)/L$，由终窗的下界直接求和。顶点也可同时限在
$$
   \mathcal A_Q(L)=
     \{x\in sK: V_Q(a,x) f_x/h>L/s^3\},\qquad
     |\mathcal A_Q(L)|\le s^3/L .
$$
由 (2)，每个固定 $L$，最后一枚以前的全部点都须属于 $\mathcal A_Q(L)$ 且两两在 $\mathcal E_Q(L)$ 中，例外的有界筛选质量趋零。$V_Q(f,f)$ 按[普通窗的前缀上冲界](../spur/lock.md#单腿交错的首根缺口与所有前缀的亏损)紧。不过这两类小集允许依报告而变。

### 仅加回中段

令 $Q_{tu}=p+T(t,u)$，$T(t,u)$ 是未除以 $m$ 的逐点时间。则还有
$$
   \int d\nu\int_{\sigma<t<u<v}
                 \frac{e^2\mathbf1_D(I_v)}{V_{Q_{tu}}(I_t,I_u)}
                    \,dt\,du\,dv
        \lesssim_K\int C_D(p)\,d\nu .                               \tag{3}
$$
这是[仅加回中段的实轴比较](../axispair/segment.md#只用中段)的真实图版本。先留 $a$ 到 $x$ 的步列，故 $\sigma$ 及 $D$ 可重读。再读 $y\to j\to f$，最后在余量 $Q_{tu}$ 中完成 $x\to y$，质量恰被分母约掉。放开零分母限制后，尚余 $x$ 前的原桥和另开的一条 $y\to f$ 桥，后者带一枚 $j$ 标记。将 $x,y$ 各放大至 $C_K (m/e) f$ 即得 (3)。因此在 (1) 同一份测度下，
$$
   \frac{V_{Q_{tu}}(I_t,I_u)}{e^2}\to\infty,\qquad
    \frac{V_p(I_t,I_u)}
         {\min(V_Q(I_t,I_u),V_{Q_{tu}}(I_t,I_u))}\to0 .              \tag{4}
$$
最后一句以[末图的弦 (3)](../axispair/chord.md#旧路后的一根弱桥)在第一坐标分离时先得分子除以 $e^2$ 紧，再用[有序二访](../frame/restart.md#结论)及高矩放开间隙。这里没有比较真实二点对任一确定增量的单调性。
