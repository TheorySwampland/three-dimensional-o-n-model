# 高斯分离磁矩使一条直连与两个端口解耦

**原格推导，待复核。** 接[两种配对组成的交替路](../bound/odd.md)。在分离磁矩为高斯的分支，得到一枚镜偶、三枚镜奇磁腿与一次面流的 Wick 公式。这里允许磁盒和在点单位无界，允许原点磁接触。不假设流的矩上界或已有流场极限。主要步骤是用六种配对的对称平均求出一项方差，而非估计近重合点的矩。

## 设定

取三维最近邻零场余弦 XY 的全格自由态，$R\to\infty$，$0<\beta_R\le\beta_\chi$，每对磁腿用 $b=g_R(\lfloor R\rfloor)$ 归一。假设固定倍率的磁轴值可比。对二、四、六枚互异位置的单位荷，原格角色矩每对除以 $b$ 后，在分离紧集局部一致收敛，极限按复高斯 Wick 配对，二点核为 $G$。不要求这个点单位下有一般体积窗的磁分布极限。

取过点的坐标或面对角镜面 $H$，上撇号为反射。位置都先取在负半侧，再按标号移到指定侧。写
$$
     r_{xy}=G(x-y'),\qquad h_{xy}=G(x-y)-r_{xy}.
$$
等式右边用物理坐标。按[折叠差分](../../../ising-to-o-n/work/sector/fold.md#有限图的折叠参数)，$h_{xy}\ge0$。下文先在有限自由盒内计算，令盒关于 $H$ 对称，取穷竭极限后再送格距极限。也可对每个 $R$ 选择足够大的对称盒，使所用有限位置表的全部普通磁矩与全格值相差 $o(b^3)$。辅助配对事件的结论对所有这样的实现一致。

## 两份匹配

取 $2m$ 个互离的负侧点，$m\le3$。各点有一个外标，物理荷为 $\epsilon_i=\pm1$，正负各 $m$ 个。取[双定向](../bound/odd.md#差方向只剩两枚通面端)，总方向 $\eta$ 的外号为 $\epsilon_i$，差方向 $\alpha$ 的外号为 $\sigma_i$。$\sigma_i=\epsilon_i$ 时标签留在负侧，$\sigma_i=-\epsilon_i$ 时移到镜侧。记按此放置的荷表为 $q(\sigma)$，以 $C(q)$ 表除以真空配分的磁矩。

在 $\eta$ 中连同镜面全配对，记外标完美匹配为 $M$。在 $\alpha$ 中镜面不配，记内部直连的匹配为 $L$，其余外端各到面。磁矩按给定 $\eta$ 配对、无向 $\alpha$ 段展开。每一条 $ij\in L$ 只要求 $\sigma_i,\sigma_j$ 异号。各个容许选择给同一质量。故
$$
 b^{-m} C(q(\sigma))
    =\sum_{M\sim\epsilon,L} D_{M,L}
                  \prod_{ij\in L}\mathbf1_{\sigma_i\ne\sigma_j} .
                                                                    \tag{1}
$$
这里 $M\sim\epsilon$ 指总方向的每对外号相反。$D_{M,L}\ge0$ 已含 $b^{-m}$，每个方向的未标圈和无外标的面到面迹都记入权。沿 $\eta$ 段改向可知，$D_{M,L}$ 在所有相容的 $\epsilon$ 间相同。若乘一个只读通面外端口、不读方向的 $[0,1]$ 测试，上述计数也保留。

**直连必为总方向的同一对。** 对互离点，
$$
                 L\not\subset M\quad\Longrightarrow\quad
                    D_{M,L}=o(1).                                  \tag{2}
$$
证明时选 $ij\in L\setminus M$。给 $M$ 选一份 $\epsilon$，使 $\epsilon_i=\epsilon_j$。对 (1) 以 $\prod_{p\in\{i,j\}}\sigma_p$ 为权，在全部 $\sigma$ 上均匀平均。右边中只有 $ij$ 直接配对的项留下，系数为 $-2^{-|L|}$。而左边的高斯极限是
$$
       \sum_{N\sim\epsilon}\prod_{ab\in N}
           \big(r_{ab}+h_{ab}\mathbf1_{\sigma_a\ne\sigma_b}\big).
                                                                    \tag{3}
$$
每个容许 $N$ 都不含 $ij$，所以同一有号平均是零。非负性给出 (2)。这个步骤只在所有位置及其像互离时用，不对重复点作换号后的高斯估计。

## 三组两项和

记 $A_M=D_{M,M}$。用全部 $\sigma$ 的乘积取 (1) 和 (3) 的有号平均，再除以 $(-1/2)^m$，得
$$
        \sum_{M\sim\epsilon}\Delta_M=o(1),\qquad
        \Delta_M=A_M-\prod_{ab\in M}h_{ab}.                         \tag{4}
$$
若 $m=2$，匹配共有三种，每一组正负号挑出其中两种。三种两项和都趋于零，故每项 $\Delta_M=o(1)$。固定 $M=xy|uv$，只取 $\sigma_u\sigma_v$ 的有号平均，按 (2) 只需保留这一种总向匹配。因 $\alpha$ 中的 $xy$ 可直接配对或两端都到面，有
$$
      D_{M,\{uv\}}+\tfrac12 A_M
          =(r_{xy}+\tfrac12 h_{xy})h_{uv}+o(1).
$$
因此
$$
                      D_{M,\{uv\}}=r_{xy}h_{uv}+o(1).               \tag{5}
$$

若 $m=3$，现在按除 $x,y$ 以外的四个 $\sigma$ 的乘积取平均，除以 $(-1/2)^2$。这四个标签必须在 $\alpha$ 中只彼此直连。由 (2)，总方向按同样两对配，最后一对只能是 $xy$。保持 $\epsilon_x=-\epsilon_y$，在其余四个标签上换遍两正两负。容许匹配给出三组两项和。将各和解开，对 $M=xy|uv|UV$，$L=\{uv,UV\}$ 逐项得到
$$
  D_{M,L}+\tfrac12 A_M
         =(r_{xy}+\tfrac12 h_{xy})h_{uv}h_{UV}+o(1),
  \qquad
  D_{M,L}=r_{xy}h_{uv}h_{UV}-\tfrac12\Delta_M+o(1).               \tag{6}
$$
此处尚未用 (4) 断言六点中每个 $\Delta_M$ 都消失。

## 在谱权以外直接取方差

在 $Q=x-y'$ 下，$x,y$ 的 $\alpha$ 外端同正，必都去面。按[直连内积](port.md#直连的加权内积)在 $Q$ 下披露全部通面段及其 $\eta$ 定向。此时 $\eta$ 有 $x-y$ 的外荷，需一并计入披露后两份相同的余荷 $s$。用同一正测度 $d\rho$，记
$$
   Z=Z_{\mathcal K}(s),\qquad
   V_{uv}=Z_{\mathcal K}(s+u-v),\qquad
   p_{uv}=\sqrt{t_u t_v},\qquad
   F_{uv}=p_{uv}V_{uv}-b h_{uv} Z .
$$
内积均在 $L^2(\rho)$。有
$$
 \begin{aligned}
     \|Z\|^2&= C(Q),\qquad
     \|V_{uv}\|^2=C(Q+u+u'-v-v'),\\
     b^{-2}\langle Z,p_{uv} V_{uv}\rangle&=r_{xy}h_{uv}+o(1),\\
     b^{-3}\langle F_{uv},F_{UV}\rangle
                          &=-\tfrac12\Delta_{xy|uv|UV}+o(1).
 \end{aligned}                                                       \tag{7}
$$
第二行在红层加 $u-v$，要求这两端直接相连，因此是 (5)，总方向不按同伴配对的贡献由 (2) 消去。第三行的未居中项在两层各加 $u-v,U-V$，即物理表 $Q+u-v+U'-V'$。四枚新标签的 $\alpha$ 号依次为 $+,-,-,+$，$\eta$ 号为 $+,-,+,-$。两套方向若在这四枚标签上采用同一匹配，唯一的容许选择就是 $uv|UV$。故直接用 (6)，再展开居中项即得 (7)。

取负侧中两个互离且与面分离的紧区域 $A,B$。将 $x,u,U$ 从 $A$ 中同一概率窗 $f$ 独立选取，将 $y,v,V$ 从 $B$ 中同一概率窗 $g$ 独立选取，各点质量为 $O(R^{-3})$。有
$$
      \boxed{\qquad
        b^{-3}\mathop{\rm Av}_{x,y}
              \left\|\mathop{\rm Av}_{u,v}F_{uv}\right\|^2=o(1).
      \qquad}                                                       \tag{8}
$$
事实上，(7) 右边的 $\Delta_{xy|uv|UV}$ 与 (4) 中其余五项有相同平均值，因为正标签与负标签各自独立同分布。可先删去任意两点距离小于 $\delta R$ 的位置表，仍保持这一对称。余下由 (4) 及 (7) 得上式在删后趋于零。

对被删部分，$\|V_{uv}\|^2\le C b^3$，即使 $u=x$ 或 $v=y$ 也如此。所有在 $A,A'$ 的标号均正，所有在 $B,B'$ 的标号均负，正负距离有固定比例下界，故只用复 Wick。$\|Z\|^2\le C b$，$h_{uv}$ 一致有界，因而 (7) 的左边在被删部分一致有界。该部分概率在格距上极限中为 $O(\delta^3)$。令 $\delta\downarrow0$ 得 (8)。这里是在独立选点后取平均向量的平方，未断言 $\|F_{uv}\|^2=o(b^3)$。

(8) 也允许 $x,u$ 用不同的概率窗，$y,v$ 同样。先给 $f,g$ 各取包含所需两个窗的严格正凸组合，用窗的支配把外层 $x,y$ 换为指定分布。再分别改变两组合的比例，用线性组合取出指定的 $u,v$ 平均。各次都只需有限个固定比例和范数三角不等式。固定四个互离小盒中任意四个位置可用这一论证，因为 $A$ 可取正标签所在两盒的并，$B$ 同理。

## 一次面流

设 $a$ 为任意模至多一、只读 $x,y$ 两枚面端的权，可以依赖 $x,y$ 但与 $u,v$ 取样无关。在 $Q+u-v$ 下限制 $\alpha$ 的 $u,v$ 直连，带权质量记为 $[d;a]$。则
$$
 \mathop{\rm Av}_{x,y}
   \left|\mathop{\rm Av}_{u,v}
      \big([d;a]-b h_{uv}[Q;a]\big)\right|
       \le \mathop{\rm Av}_{x,y}
        \left(\|Z\|\left\|\mathop{\rm Av}_{u,v}F_{uv}\right\|\right)
       =o(b^2).
                                                                    \tag{9}
$$
左侧 $a$ 在两项中用同一份端口读数，Cauchy 直接用 (8)。因 (2)，若交换 $u,v$ 的物理号，只需反转对应 $\eta$ 段，(9) 在互离小盒中仍成立。

最后固定四个互离负侧小盒及各自的独立概率窗，物理号两正两负。记 $J_{w,I}(\sigma)$ 是指标子集 $I$ 上的带荷面流，$w$ 为模不超过一的任意面权，$C_I(\sigma)$ 为相应磁矩，均依 $\epsilon$ 配置，只对中性子集使用。取 $p$ 为四个标签中指定的一个，则
$$
\begin{aligned}
  &2^{-4}\sum_\sigma\Big(\prod_{i\ne p}\sigma_i\Big)
          \mathop{\rm Av} J_{w,\{1,2,3,4\}}(\sigma)\\
  &\quad= \sum_{\substack{i\ne p\\\epsilon_i=-\epsilon_p}}
     \left(2^{-2}\sum_{\sigma_p,\sigma_i}\sigma_i
                     \mathop{\rm Av}_{p,i} J_{w,\{p,i\}}(\sigma)\right)
     \left(2^{-2}\sum_{\sigma_j,\sigma_k}\sigma_j\sigma_k
                     \mathop{\rm Av}_{j,k} C_{\{j,k\}}(\sigma)\right)
                  +o(b^2),\qquad \{j,k\}=\{1,2,3,4\}\setminus\{p,i\}.
\end{aligned}                                                       \tag{10}
$$
由[一偶三奇的端口展开](../bound/odd.md#差方向只剩两枚通面端)，有号平均中除 $p$ 外恰有另一枚通面标签 $i$，$j,k$ 必直连。按 (2)，$p,i$ 的物理号相反。直连对给出的有号平均系数由 (3) 为 $-b h_{jk}/2+o(b)$。式 (9) 保留 $i$ 的面权，故得 (10)，未用混合流的正则性。
