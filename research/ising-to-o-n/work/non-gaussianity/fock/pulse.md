# 换臂以后的整段磁响应须沿卸下的路发散

**研究推导，待复核。** 用[三臂接点](graft.md#一处真正的三臂接点)的三维零场三、四分量、偶周期磁化率端点同温周期热力学极限、W、宽二荷纪录及有效图 $q$。沿用该页的弱桥 $\nu$、停法 $\sigma$、选集 $D$、原后段 $\widetilde A$、换臂后的主桥 $\widetilde\Gamma$ 和测度 $\mathcal F$。$m=s^3 b_s,\ e=b_s/\sqrt{g_s},\ d=b_s/g_s$。位置留在格上，时间已除以 $m$。

## 整桥给出的响应

对任一真实主桥 $\Gamma$、末图 $p$、可测的时间子集 $I\subset\{t:I_t\in sK\}$，定义
$$
               P_I(\Gamma,j)=\frac1{e^2}\int_I V_p(I_t,j)\,dt ,
                             \qquad j\in sK .
$$
$P_{\rm all}$ 表取紧盒内全部时间。$I$ 可由整桥确定。则
$$
 \boxed{\begin{aligned}
     &\mathbb E_\nu\ \frac1{s^3}\sum_{sK}d\,P_{\rm all}(\Gamma,j)
                                                 \ \lesssim_K 1 ,\\
     &\int d\mathcal F\int_{t<u<v}
        \mathbf1_{\{I_u\in sK,\ I_v\in D\}}
        \mathbf1_{\{t\in I(\widetilde\Gamma),\
                P_{I(\widetilde\Gamma)}(\widetilde\Gamma,I_u)\le M\}}
                      \,du\,dv
            \ \lesssim_K M\,\mathbb E_\nu\frac1m\sum_{j\in D}B_j^p(f,f).
       \end{aligned}}                                                \tag{1}
$$
第二行的 $I_u,I_v$ 是**原路径**在卸下的这支上的位置。响应取在已经换掉这支的图上，且积掉了接点所在的一整段时间。与[末图局部能量](graft.md#一处真正的三臂接点)不同，取 $I$ 在一座与 $I_u$ 正距的小盒内即可，两边不必有近对。

### 有限图计算

给出原桥，再在末图接 $x\to f$。若原桥在 $x$ 取一枚原始时间，则这份总质量是
$$
   \int T_x V_p(x,f)\,d\nu
       =\tfrac16\langle z_x^3\bar z_W\bar z_f^2\rangle_q
       \le\frac{B_x^q(f,f)}{V_q(x,f)}B_x^q(W,f).                    \tag{2}
$$
等号把三枚带编号的同号 $x$ 腿分别接到三个反号端。按[三荷的单侧比较](../axispair/chord.md#有限图比较)取对侧为 $f$ 即得不等式，该步只用非负外腿，不要求对侧为单点。等价地，在 $F=\langle\exp(z_x+u\bar z_f+v\bar z_W)\rangle$ 的 $F_u$ 上用 Rayleigh，再令 $u=v=0$。由[合格角词](../frame/chamber.md#结论)，紧盒内 $B_x^q(f,f)\lesssim b_s$，$V_q(x,f)\gtrsim\sqrt{g_s}$。故
$$
       \mathbb E_\nu\int_{I_t\in sK}\frac{V_p(I_t,f)}e\,dt
                       \lesssim_K \mathbb E_\nu L(sK)\lesssim_K1 .
$$
也就是说 $\mathcal F$ 总质量有界。又 $f_j\gtrsim_K e/m$，用 $m/s^3=b_s=d^{-1}e^2$，得 (1) 第一行。

为证第二行，先交换两臂。给出新主桥后把 $u$ 处格点记作 $i$，$v$ 处记作 $j$。在这一节将新主桥和它的末图写回 $\Gamma,p$。被卸下的一支从 $x=I_t$ 起步，按[第一段的两块比较 (5)](../axispair/dual.md#只含真实核的三次式)，其两枚原始时间的有序质量至多
$$
                           V_p(x,i) B_j^p(i,f).
$$
由于 $D$ 在 $t$ 以前已知，所有选择只看 $\Gamma,t,i,j$。把 $t$ 的可用范围放至 $I(\Gamma)$，只在 $P_I\le M$ 处取和。故 (1) 第二行左侧至多
$$
    \mathbb E_\nu\frac{e}{m^2}
        \sum_{i\in sK,\ P_I(\Gamma,i)\le M}P_I(\Gamma,i)
                                  \sum_{j\in D}B_j^p(i,f)
           \lesssim_K M\,\mathbb E_\nu\frac1m\sum_{j\in D}B_j^p(f,f).
$$
这里直接用 $f_i$ 的下界，不需要对任何已选集合求外部体积上界。

## 在未加权的三刀中

在
$$
    \mathbf1_{\{\sigma<t<u<v,\ I_t,I_u\in sK,\ I_v\in D\}}d\nu\,dt\,du\,dv
$$
上先限于 $V_p(I_t,f)\ge c e$，$c>0$ 固定，再由 $p$ 上的 $I_t\to f$ **概率**读 $A$。则对任一固定 $a,r>0$，
$$
   \frac1{e^2}
      \int_{\substack{|l-t|<a,\ \widetilde I_l\in sK\\
                      |\widetilde I_l-I_t|_\infty<rs}}
              V_{\widetilde p}(\widetilde I_l,I_u)\,dl
                      \longrightarrow+\infty
                             \quad\text{依测度}.                     \tag{3}
$$
确实在给定限制下从 $\mathcal F$ 换回只付 $1/c$。把盒分成有限份，各份直径小于 $rs$。在新主桥上按**只在紧盒内增加的钟**或原时间分段；若用原时间分段，总寿命未必紧，应按如下方式处理。只取原时间上有明显紧盒时间的区间并不能自动覆盖大多数紧盒时间。因此 (3) 中 $|l-t|$ 统一约定为从 $l$ 到 $t$ 在紧盒内累计的定标时间，积分元仍为原定标时间。将这个钟截在固定高度，分成长度小于 $a$ 的有限段；接点处钟在原桥和新桥上相同，截掉部分由原桥紧盒时间高矩支付。对各时空片在 (1) 取 $I$，然后去掉截断，即得 (3)。

在 $d$ 有正底时，(1) 首行意味着 $\{j:P_{\rm all}(\Gamma,j)>M\}$ 在原桥概率下的平均体积比例为 $O(1/M)$。这一点不保证按换臂后带三刀的测度也有相同平均。要用 (3) 排除奇异，仍须控制接点处弱桥末图响应过低，或者说明在该两臂试验下所测的整段响应不会发散。
